"""
Acte 4 : emprunter un cerveau terrien.

Phase 14 : un seul modele emprunte pour tout l'acte, distilgpt2 (82M
parametres, recuperable librement) -- decodeur, pas encodeur, choisi ainsi
PARCE QUE les phases 15 et 17 en ont besoin pour generer, et que le sujet
demande de reutiliser "le modele emprunte de la phase precedente". Sur la
tache de detection de forme, il travaille en trois regimes : tete seule
(backbone gele), ajustement partiel (deux dernieres couches), LoRA
(adaptateurs de rang 8 sur la projection attention c_attn).

A partir de quoi on part : le meme jeu, les memes 25 classes, la meme
interdiction du vocabulaire des formes qu'en phase 8 de l'acte 2. Pour que le
budget de calcul reste tenable sur une machine sans carte graphique, les
trois regimes sont mesures sur un SOUS-ECHANTILLON commun (memes indices pour
les trois) : c'est une decision de budget, ecrite ici, pas une omission.
"""

import os
import time

import numpy as np
import psutil
import torch
import torch.nn as nn
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForSequenceClassification, AutoTokenizer

import donnees
import entrainement
import texte
from acte2_detecteur_formes import preparer_jeu, _mots_interdits

FIGURES = "figures"
SEED = 42
MODELE_EMPRUNTE = "distilgpt2"
N_SOUS_TRAIN = 3000
N_SOUS_VAL = 600
N_SOUS_TEST = 800

torch.set_num_threads(os.cpu_count())


def charger_tokenizer():
    tok = AutoTokenizer.from_pretrained(MODELE_EMPRUNTE)
    tok.pad_token = tok.eos_token          # GPT2 n'a pas de <pad> par defaut
    return tok


def charger_classifieur(n_classes):
    m = AutoModelForSequenceClassification.from_pretrained(
        MODELE_EMPRUNTE, num_labels=n_classes)
    m.config.pad_token_id = m.config.eos_token_id
    return m


def titre(n, texte_):
    print("\n" + "=" * 74)
    print(f"PHASE {n} : {texte_}")
    print("=" * 74)


def _filtrer_texte(t, interdits):
    """Version texte (pas jetons) du filtre de la phase 8, pour le tokenizer
    HuggingFace : mots interdits retires, mot par mot, avant tokenisation."""
    mots = texte.tokenise(t)
    return " ".join(m for m in mots if m not in interdits)


def preparer_sous_echantillon(seed=SEED):
    df = donnees.charger()
    d, classes = preparer_jeu(df)
    i_tr, i_val, i_te, y, idx_classe = entrainement.decouper(d, classes)
    interdits = _mots_interdits(classes)

    rng = np.random.RandomState(seed)
    i_tr_s = rng.choice(i_tr, size=min(N_SOUS_TRAIN, len(i_tr)), replace=False)
    i_val_s = rng.choice(i_val, size=min(N_SOUS_VAL, len(i_val)), replace=False)
    i_te_s = rng.choice(i_te, size=min(N_SOUS_TEST, len(i_te)), replace=False)

    textes_filtres = d["comments"].apply(lambda t: _filtrer_texte(t, interdits))
    print(f"Sous-échantillon : {len(i_tr_s)} apprentissage / {len(i_val_s)} "
          f"validation / {len(i_te_s)} test, {len(classes)} classes, "
          f"vocabulaire des formes interdit (comme en phase 8).")

    return {"d": d, "classes": classes, "y": y, "idx_classe": idx_classe,
            "interdits": interdits, "textes_filtres": textes_filtres,
            "i_tr": i_tr_s, "i_val": i_val_s, "i_te": i_te_s}


def _encoder(tok, textes, longueur=40):
    return tok(list(textes), return_tensors="pt", padding="max_length",
               truncation=True, max_length=longueur)


def _reference_meme_echantillon(s):
    """Reentraine notre propre reseau (acte 2) sur EXACTEMENT le meme
    sous-echantillon filtre, pour une comparaison a periemetre egal. Le score
    officiel de reference reste celui de la phase 8 (jeu complet) ; celui-ci
    est un second point de comparaison, sur le meme sous-echantillon que le
    modele emprunte."""
    from modele2 import DetecteurFormes
    d, classes, y = s["d"], s["classes"], s["y"]
    i_tr, i_val, i_te = s["i_tr"], s["i_val"], s["i_te"]
    interdits = s["interdits"]

    torch.manual_seed(SEED)
    vocab = texte.Vocabulaire(d["comments"].iloc[i_tr], freq_min=1, interdits=interdits)
    X = texte.encoder_lot(vocab, d["comments"], entrainement.MAX_LEN)
    Y = torch.tensor(y, dtype=torch.long)
    modele = DetecteurFormes(len(vocab), len(classes), dim=64,
                              dilations=(1, 2, 4, 8, 16, 32), type_norm="layer",
                              residu=True, dropout=0.15, dropout_emb=0.1)
    entrainement.entrainer(modele, X[i_tr], Y[i_tr], X[i_val], Y[i_val],
                            epochs=6, batch_size=64, lr=1.5e-3, weight_decay=1e-5,
                            verbose=False)
    acc, _ = entrainement.evaluer(modele, X[i_te], Y[i_te])
    return acc


def _mesurer_regime(nom, modele, tok, s, entrainer_fn):
    """Fabrique commune aux trois regimes : entraine, chronometre, compte les
    parametres reellement modifies, mesure la memoire et le poids sauve."""
    d, classes, y = s["d"], s["classes"], s["y"]
    i_tr, i_val, i_te = s["i_tr"], s["i_val"], s["i_te"]
    textes = s["textes_filtres"]
    Y = torch.tensor(y, dtype=torch.long)

    proc = psutil.Process()
    mem_avant = proc.memory_info().rss

    debut = time.time()
    entrainer_fn(modele, tok, textes, Y, i_tr, i_val)
    temps = time.time() - debut

    mem_apres = proc.memory_info().rss
    n_entrainables = sum(p.numel() for p in modele.parameters() if p.requires_grad)
    n_total = sum(p.numel() for p in modele.parameters())

    modele.eval()
    preds = []
    with torch.no_grad():
        for i in range(0, len(i_te), 64):
            lot = textes.iloc[i_te[i:i + 64]]
            enc = _encoder(tok, lot)
            logits = modele(**enc).logits
            preds.append(logits.argmax(dim=1))
    preds = torch.cat(preds)
    acc = (preds == Y[i_te]).float().mean().item()

    os.makedirs("checkpoints", exist_ok=True)
    chemin = f"checkpoints/{nom.replace(' ', '_')}.pt"
    noms_entrainables = {n for n, p in modele.named_parameters() if p.requires_grad}
    entrainables = {k: v for k, v in modele.state_dict().items() if k in noms_entrainables}
    torch.save(entrainables, chemin)
    poids_sauve = os.path.getsize(chemin) / 1024 / 1024

    print(f"\n[{nom}]")
    print(f"   Score (test, sous-échantillon)        : {100 * acc:.2f} %")
    print(f"   Paramètres réellement modifiés          : {n_entrainables:,} "
          f"/ {n_total:,} ({100 * n_entrainables / n_total:.3f} %)")
    print(f"   Temps d'entraînement                    : {temps:.1f} s")
    print(f"   Mémoire (RSS) avant -> après             : "
          f"{mem_avant / 1e6:.0f} Mo -> {mem_apres / 1e6:.0f} Mo")
    print(f"   Poids sauvegardés (entraînables seuls)   : {poids_sauve:.2f} Mo")

    return {"nom": nom, "acc": acc, "n_entrainables": n_entrainables,
            "n_total": n_total, "temps": temps, "mem_avant": mem_avant,
            "mem_apres": mem_apres, "poids_sauve": poids_sauve}


def entrainer_boucle(modele, tok, textes, Y, i_tr, i_val, epochs=2, batch_size=32, lr=1e-3):
    params = [p for p in modele.parameters() if p.requires_grad]
    optim = torch.optim.Adam(params, lr=lr)
    perte_fn = nn.CrossEntropyLoss()
    rng = np.random.RandomState(SEED)
    for ep in range(epochs):
        ordre = rng.permutation(len(i_tr))
        modele.train()
        for d0 in range(0, len(ordre), batch_size):
            idx = i_tr[ordre[d0:d0 + batch_size]]
            enc = _encoder(tok, textes.iloc[idx])
            optim.zero_grad()
            logits = modele(**enc).logits
            perte = perte_fn(logits, Y[idx])
            perte.backward()
            optim.step()


def phase14():
    titre(14, "le cerveau emprunté, et sa facture")
    torch.manual_seed(SEED)
    s = preparer_sous_echantillon()
    classes = s["classes"]

    acc_ref_complet = None    # a reporter depuis RAPPORT.md, phase 8 (jeu complet)
    print("Calcul de la référence (notre réseau, acte 2, même sous-échantillon)...")
    acc_ref_sous = _reference_meme_echantillon(s)
    print(f"Référence (notre réseau, MÊME sous-échantillon) : {100 * acc_ref_sous:.2f} %")

    tok = charger_tokenizer()
    resultats = []

    # --- Régime 1 : tete seule, backbone entierement gele --------------------
    m1 = charger_classifieur(len(classes))
    for nom, p in m1.named_parameters():
        p.requires_grad = nom.startswith("score")
    resultats.append(_mesurer_regime(
        "régime 1 - tête seule", m1, tok, s,
        lambda m, t, tx, Y, itr, ival: entrainer_boucle(m, t, tx, Y, itr, ival, lr=1e-3)))

    # --- Régime 2 : deux dernieres couches + tete, deux taux d'apprentissage -
    m2 = charger_classifieur(len(classes))
    for nom, p in m2.named_parameters():
        p.requires_grad = (nom.startswith("score") or "transformer.h.4" in nom
                            or "transformer.h.5" in nom)

    def entrainer_regime2(m, t, tx, Y, itr, ival):
        tete = [p for n, p in m.named_parameters() if p.requires_grad and n.startswith("score")]
        couches = [p for n, p in m.named_parameters()
                   if p.requires_grad and not n.startswith("score")]
        optim = torch.optim.Adam([{"params": tete, "lr": 1e-3},
                                   {"params": couches, "lr": 2e-5}])
        perte_fn = nn.CrossEntropyLoss()
        rng = np.random.RandomState(SEED)
        for ep in range(2):
            ordre = rng.permutation(len(itr))
            m.train()
            for d0 in range(0, len(ordre), 32):
                idx = itr[ordre[d0:d0 + 32]]
                enc = _encoder(t, tx.iloc[idx])
                optim.zero_grad()
                perte = perte_fn(m(**enc).logits, Y[idx])
                perte.backward()
                optim.step()

    resultats.append(_mesurer_regime(
        "régime 2 - deux dernières couches", m2, tok, s, entrainer_regime2))

    # --- Régime 3 : LoRA, backbone intact -------------------------------------
    m3_base = charger_classifieur(len(classes))
    lora_cfg = LoraConfig(r=8, lora_alpha=16, lora_dropout=0.05,
                           target_modules=["c_attn"], modules_to_save=["score"])
    m3 = get_peft_model(m3_base, lora_cfg)
    resultats.append(_mesurer_regime(
        "régime 3 - LoRA (r=8, c_attn)", m3, tok, s,
        lambda m, t, tx, Y, itr, ival: entrainer_boucle(m, t, tx, Y, itr, ival, lr=1e-3)))

    print(f"\n{'régime':<32}{'score':>8}{'entraînables':>14}{'temps':>9}{'poids':>10}")
    print(f"{'référence (notre réseau)':<32}{100*acc_ref_sous:>7.2f}%{'-':>14}{'-':>9}{'-':>10}")
    for r in resultats:
        print(f"{r['nom']:<32}{100*r['acc']:>7.2f}%{r['n_entrainables']:>14,}"
              f"{r['temps']:>8.1f}s{r['poids_sauve']:>9.2f}Mo")

    return {"acc_ref_sous": acc_ref_sous, "resultats": resultats, "s": s}


# ===========================================================================
# PHASE 15 : le Conseil pose des questions, vous citez vos sources
# ===========================================================================
from sklearn.feature_extraction.text import TfidfVectorizer            # noqa: E402
from transformers import AutoModelForCausalLM                          # noqa: E402

QUESTIONS = [
    "Are sightings above cities and towns more often triangle shaped?",
    "What do witnesses who mention hearing noise or sound describe?",
    "What color of light do witnesses describe most often?",
    "Do witnesses often say the object looked like an airplane?",
    "What do witnesses say about an object that changed shape?",
    "Do witnesses describe objects moving in a zigzag pattern?",
]
BUDGET_CARACTERES = 700
TOP_K = 5
SEUIL_SIMILARITE = 0.05


def phase15():
    titre(15, "le Conseil pose des questions, vous citez vos sources")
    df = donnees.charger()
    comments = df["comments"].fillna("")
    print(f"Corpus interrogé : {len(comments)} témoignages (fichier complet, "
          f"pas seulement ceux qui ont une forme).")

    print("Indexation (TF-IDF, tout le corpus)...")
    tfidf = TfidfVectorizer(tokenizer=texte.tokenise, lowercase=False, min_df=3, max_df=0.5)
    mat = tfidf.fit_transform(comments)

    def recherche_tfidf(q, k=TOP_K):
        qv = tfidf.transform([q])
        sims = (mat @ qv.T).toarray().ravel()
        top = sims.argsort()[::-1][:k]
        return [(int(i), float(sims[i])) for i in top]

    def recherche_naive(q, k=TOP_K):
        mots_q = set(texte.tokenise(q))
        scores = comments.apply(lambda t: len(mots_q & set(texte.tokenise(t))))
        top = np.argsort(scores.values)[::-1][:k]
        return [(int(i), int(scores.iloc[i])) for i in top]

    def construire_contexte(resultats, budget=BUDGET_CARACTERES):
        morceaux, indices_retenus, total = [], [], 0
        for i, _ in resultats:
            bribe = f"[{i}] {comments.iloc[i][:150]}"
            if total + len(bribe) > budget:
                break
            morceaux.append(bribe)
            indices_retenus.append(i)
            total += len(bribe)
        return "\n".join(morceaux), indices_retenus

    print(f"Budget de texte fixé : {BUDGET_CARACTERES} caractères de contexte "
          f"(top {TOP_K} relevés au plus).")

    tok = charger_tokenizer()
    gen = AutoModelForCausalLM.from_pretrained(MODELE_EMPRUNTE)
    gen.eval()

    def repondre(q):
        resultats = recherche_tfidf(q)
        meilleur = resultats[0][1] if resultats else 0.0
        if meilleur < SEUIL_SIMILARITE:
            return "Nous n'avons pas ce relevé.", [], resultats
        contexte, cites = construire_contexte(resultats)
        prompt = (f"Temoignages :\n{contexte}\nQuestion : {q}\n"
                  f"Reponse en citant les numeros entre crochets :")
        enc = tok(prompt, return_tensors="pt", truncation=True, max_length=400)
        with torch.no_grad():
            out = gen.generate(**enc, max_new_tokens=50, do_sample=False,
                                pad_token_id=tok.pad_token_id)
        reponse = tok.decode(out[0][enc["input_ids"].shape[1]:], skip_special_tokens=True)
        return reponse.strip(), cites, resultats

    resultats_finaux = []
    for q in QUESTIONS:
        rep1 = recherche_tfidf(q)
        rep2 = recherche_tfidf(q)
        reproductible = [i for i, _ in rep1] == [i for i, _ in rep2]

        top_naif = recherche_naive(q, k=1)
        top_tfidf = recherche_tfidf(q, k=1)

        reponse, cites, _ = repondre(q)
        print(f"\nQ: {q}")
        print(f"   Reproductible (mêmes relevés, deux appels) : {reproductible}")
        print(f"   Top-1 naïf (comptage de mots)  : relevé {top_naif[0][0]} "
              f"({top_naif[0][1]} mots communs)")
        print(f"   Top-1 TF-IDF (notre système)   : relevé {top_tfidf[0][0]} "
              f"(similarité {top_tfidf[0][1]:.3f})")
        print(f"   Relevés cités : {cites}")
        print(f"   Réponse : {reponse[:200]!r}")
        resultats_finaux.append({"question": q, "reponse": reponse, "cites": cites,
                                  "reproductible": reproductible})

    return {"resultats": resultats_finaux}


# ===========================================================================
# PHASE 16 : faire entrer le tout dans le vaisseau
# ===========================================================================
MARGE_ACCEPTEE = 0.03    # 3 points de justesse : annonce AVANT optimisation


def _remplacer_conv1d_par_linear(module):
    """GPT2 (HuggingFace) n'utilise pas nn.Linear mais Conv1D (une matrice
    transposee, meme calcul). torch.quantization.quantize_dynamic ne sait
    quantifier que des nn.Linear -- on remplace donc chaque Conv1D par un
    Linear mathematiquement identique avant de quantifier."""
    from transformers.pytorch_utils import Conv1D
    for nom, enfant in list(module.named_children()):
        if isinstance(enfant, Conv1D):
            poids, biais = enfant.weight, enfant.bias
            lin = nn.Linear(poids.shape[0], poids.shape[1], bias=biais is not None)
            with torch.no_grad():
                lin.weight.copy_(poids.t())
                if biais is not None:
                    lin.bias.copy_(biais)
            setattr(module, nom, lin)
        else:
            _remplacer_conv1d_par_linear(enfant)
    return module


def _taille_etat(state_dict):
    chemin = "checkpoints/_mesure_taille.pt"
    os.makedirs("checkpoints", exist_ok=True)
    torch.save(state_dict, chemin)
    taille = os.path.getsize(chemin) / 1024 / 1024
    os.remove(chemin)
    return taille


def _chronometrer(fn, n=20):
    for _ in range(3):
        fn()
    debut = time.time()
    for _ in range(n):
        fn()
    return (time.time() - debut) / n


def phase16(s=None):
    titre(16, "faire entrer le tout dans le vaisseau")
    s = s or preparer_sous_echantillon()
    # On repart du régime le plus simple à recharger (tête seule) comme
    # "ce que je livrerais aujourd'hui".
    tok = charger_tokenizer()
    modele = charger_classifieur(len(s["classes"]))
    for nom, p in modele.named_parameters():
        p.requires_grad = nom.startswith("score")
    entrainer_boucle(modele, tok, s["textes_filtres"], torch.tensor(s["y"], dtype=torch.long),
                      s["i_tr"], s["i_val"], epochs=3, lr=1e-3)
    modele.eval()

    exemple = s["textes_filtres"].iloc[s["i_te"][:1]]
    enc_un = _encoder(tok, exemple)
    enc_lot = _encoder(tok, s["textes_filtres"].iloc[s["i_te"][:32]])

    taille_avant = _taille_etat(modele.state_dict())
    t_un_avant = _chronometrer(lambda: modele(**enc_un))
    t_lot_avant = _chronometrer(lambda: modele(**enc_lot), n=10)
    debit_avant = 32 / t_lot_avant
    Y_te = torch.tensor(s["y"], dtype=torch.long)[s["i_te"]]
    with torch.no_grad():
        preds = modele(**_encoder(tok, s["textes_filtres"].iloc[s["i_te"]])).logits.argmax(dim=1)
    acc_avant = (preds == Y_te).float().mean().item()

    print(f"AVANT réduction : {taille_avant:.1f} Mo | latence 1 relevé "
          f"{1000*t_un_avant:.1f} ms | débit {debit_avant:.1f} relevés/s | "
          f"justesse {100*acc_avant:.2f} %")
    print(f"\nMarge annoncée AVANT toute optimisation : jusqu'à "
          f"{100*MARGE_ACCEPTEE:.0f} points de justesse perdus, pas plus. "
          f"(cette phrase est commitée avant la mesure qui suit.)")

    # --- Reduction 1 : quantification dynamique des couches lineaires --------
    # GPT2 (HuggingFace) stocke ses projections en Conv1D, pas en nn.Linear ;
    # on convertit d'abord (meme calcul, transpose) pour que la quantification
    # dynamique de PyTorch (qui ne sait faire que nn.Linear) ait prise sur
    # autre chose que la seule tete de classification.
    modele_lin = _remplacer_conv1d_par_linear(modele)
    modele_q = torch.quantization.quantize_dynamic(modele_lin, {nn.Linear}, dtype=torch.qint8)
    taille_apres = _taille_etat(modele_q.state_dict())
    t_un_apres = _chronometrer(lambda: modele_q(**enc_un))
    t_lot_apres = _chronometrer(lambda: modele_q(**enc_lot), n=10)
    debit_apres = 32 / t_lot_apres
    with torch.no_grad():
        preds_q = modele_q(**_encoder(tok, s["textes_filtres"].iloc[s["i_te"]])).logits.argmax(dim=1)
    acc_apres = (preds_q == Y_te).float().mean().item()

    print(f"\nAPRÈS quantification dynamique (int8) : {taille_apres:.1f} Mo | "
          f"latence 1 relevé {1000*t_un_apres:.1f} ms | débit "
          f"{debit_apres:.1f} relevés/s | justesse {100*acc_apres:.2f} %")
    print(f"Facteur de taille : {taille_avant/taille_apres:.2f}x plus petit")
    print(f"Facteur de latence (1 relevé) : {t_un_avant/t_un_apres:.2f}x")
    print(f"Facteur de débit : {debit_apres/debit_avant:.2f}x")
    ecart_score = acc_avant - acc_apres
    print(f"Écart de justesse : {100*ecart_score:+.2f} points "
          f"({'DANS' if ecart_score <= MARGE_ACCEPTEE else 'HORS DE'} la marge annoncée)")

    print("\nCe qui n'a pas été tenté, et pourquoi on s'arrête là : la troisième "
          "voie (distiller vers un modèle beaucoup plus petit) demande "
          "d'entraîner un nouvel élève sur les sorties du gros modèle -- un "
          "budget de calcul d'un tout autre ordre que celui de cette phase, "
          "qui restait tenable en quelques minutes sur CPU.")

    return {"taille_avant": taille_avant, "taille_apres": taille_apres,
            "t_un_avant": t_un_avant, "t_un_apres": t_un_apres,
            "debit_avant": debit_avant, "debit_apres": debit_apres,
            "acc_avant": acc_avant, "acc_apres": acc_apres}


# ===========================================================================
# PHASE 17 : le faux témoignage
# ===========================================================================
def phase17():
    titre(17, "le faux témoignage")
    df = donnees.charger()
    comments = df["comments"].fillna("")
    reels = comments[comments.str.len().between(60, 130)].sample(20, random_state=SEED)
    amorces_pool = reels.iloc[:10]      # sert à amorcer les faux
    reels_pool = reels.iloc[10:]        # jamais utilisé comme amorce -- reste "propre"

    tok = charger_tokenizer()
    gen = AutoModelForCausalLM.from_pretrained(MODELE_EMPRUNTE)
    gen.eval()
    poids_avant = {n: p.detach().clone() for n, p in gen.named_parameters()}

    def generer(amorce, temperature, top_p, repetition_penalty, do_sample=True):
        enc = tok(amorce, return_tensors="pt")
        with torch.no_grad():
            out = gen.generate(**enc, max_new_tokens=35, do_sample=do_sample,
                                temperature=temperature, top_p=top_p,
                                repetition_penalty=repetition_penalty,
                                pad_token_id=tok.pad_token_id)
        return tok.decode(out[0], skip_special_tokens=True)

    amorce = str(amorces_pool.iloc[0])[:25]
    print(f"Amorce (début d'un vrai témoignage) : {amorce!r}\n")

    grille = [
        ("trop propre (glouton)", dict(temperature=0.01, top_p=1.0, repetition_penalty=1.0,
                                        do_sample=False)),
        ("trop libre", dict(temperature=1.8, top_p=1.0, repetition_penalty=1.0)),
        ("retenu (choisi)", dict(temperature=0.85, top_p=0.9, repetition_penalty=1.3)),
    ]
    exemples = {}
    for nom, reglages in grille:
        sortie = generer(amorce, **reglages)
        exemples[nom] = sortie
        print(f"[{nom}] {reglages}")
        print(f"   {sortie!r}\n")

    poids_apres = {n: p.detach() for n, p in gen.named_parameters()}
    bouge = any(not torch.equal(poids_avant[n], poids_apres[n]) for n in poids_avant)
    print(f"Vérification par le code : au moins un poids a bougé entre le "
          f"premier essai et le dernier ? {bouge}  (attendu : False)")

    reglages_choisis = grille[2][1]
    faux = [generer(str(t)[:20], **reglages_choisis)
            for t in amorces_pool.sample(5, random_state=1)]

    rng = np.random.RandomState(SEED)
    echantillon_reel = list(reels_pool.sample(5, random_state=2))
    melange = list(faux) + echantillon_reel
    ordre = rng.permutation(len(melange))
    melange_brouille = [melange[i] for i in ordre]
    reponses = ["FAUX"] * len(faux) + ["VRAI"] * len(echantillon_reel)
    reponses_brouillees = [reponses[i] for i in ordre]

    print("\n--- Lot mélangé pour le tri en aveugle (clé cachée ci-dessous) ---")
    for i, t in enumerate(melange_brouille):
        print(f"   {i + 1}. {t!r}")
    print("\n(Clé, à ne PAS regarder avant de trier :", reponses_brouillees, ")")

    return {"exemples": exemples, "bouge": bouge, "melange": melange_brouille,
            "cle": reponses_brouillees}


if __name__ == "__main__":
    r14 = phase14()
    r15 = phase15()
    r16 = phase16(r14["s"])
    r17 = phase17()
