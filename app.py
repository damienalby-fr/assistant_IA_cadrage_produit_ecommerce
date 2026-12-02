import os
from typing import Optional

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


st.set_page_config(
    page_title="Cadrage produit e-commerce B2B",
    page_icon="🧭",
    layout="wide",
)


def get_api_key() -> Optional[str]:
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if key:
        return key
    try:
        return st.secrets.get("OPENAI_API_KEY", "").strip() or None
    except Exception:
        return None


def build_prompt(site_type: str, user_type: str, request: str, context: str, constraints: str) -> str:
    return f"""Tu es un assistant de cadrage produit pour une équipe e-commerce B2B.
À partir du brief ci-dessous, prépare un premier cadrage à faire valider par un Product Manager et les équipes concernées.

Règles :
- N'invente aucun fait ni aucune décision métier.
- Signale les informations manquantes sous forme de questions ou d'hypothèses à valider.
- Formule des critères d'acceptation observables et testables.
- Reste concis, en français, et distingue clairement les faits du brief des propositions.
- Ne donne pas d'avis juridique, de sécurité ou de conformité présenté comme définitif.

Réponds avec ces rubriques Markdown :
1. Reformulation du besoin
2. Proposition de user story
3. Critères d'acceptation (Given / When / Then)
4. Questions à clarifier
5. Dépendances et risques à examiner
6. Première découpe en tâches

Brief :
- Type de site : {site_type}
- Utilisateur concerné : {user_type}
- Demande : {request}
- Contexte connu : {context or 'Non précisé'}
- Contraintes : {constraints or 'Non précisées'}
"""


st.title("Assistant de cadrage produit")
st.subheader("E-commerce B2B")
st.write(
    "Transformez une demande métier en première proposition de user story, de critères "
    "d’acceptation et de points à clarifier. L’équipe produit garde la décision finale."
)

with st.sidebar:
    st.header("À propos")
    st.write("Prototype de portfolio : le résultat est une aide au cadrage, pas une spécification validée.")
    st.caption("N’utilisez pas de données personnelles, client ou confidentielles.")

with st.form("brief_form"):
    left, right = st.columns(2)
    with left:
        site_type = st.selectbox(
            "Type de site",
            ["Site e-commerce B2B", "Portail client B2B", "Catalogue multi-sites", "Autre"],
        )
        user_type = st.text_input("Utilisateur concerné", placeholder="Ex. acheteur d’un compte professionnel")
        request = st.text_area(
            "Demande métier",
            height=150,
            placeholder="Ex. Permettre à un acheteur de demander un devis pour plusieurs références.",
        )
    with right:
        context = st.text_area("Contexte connu", height=100, placeholder="Parcours actuel, problème observé…")
        constraints = st.text_area("Contraintes connues", height=100, placeholder="Règles, outils, pays, délais…")
        st.caption("Les champs facultatifs peuvent rester vides : l’assistant fera ressortir les questions ouvertes.")

    submitted = st.form_submit_button("Créer une proposition de cadrage", type="primary")

if submitted:
    if len(request.strip()) < 20:
        st.error("Décris la demande métier en au moins quelques mots (20 caractères minimum).")
    else:
        api_key = get_api_key()
        if not api_key:
            st.error(
                "Clé API absente. Définissez OPENAI_API_KEY dans votre environnement local "
                "ou dans les secrets de l’application. Ne publiez jamais cette clé dans le dépôt."
            )
            st.info("Un abonnement ChatGPT ne fournit pas automatiquement une clé API.")
        else:
            with st.spinner("Préparation de la proposition…"):
                try:
                    client = OpenAI(api_key=api_key)
                    response = client.responses.create(
                        model=os.getenv("OPENAI_MODEL", "gpt-6-luna"),
                        input=build_prompt(site_type, user_type, request, context, constraints),
                        max_output_tokens=1400,
                    )
                    st.session_state["draft"] = response.output_text
                except Exception as exc:
                    st.error("La génération a échoué. Vérifiez la clé API, l’accès au modèle et la connexion.")
                    st.caption(f"Détail technique : {type(exc).__name__}")

if st.session_state.get("draft"):
    st.divider()
    st.markdown("### Proposition à relire")
    st.warning("Cette sortie est générée par IA. Vérifiez chaque point avant de l’utiliser dans un backlog.")
    st.markdown(st.session_state["draft"])
    st.download_button(
        "Télécharger la proposition en Markdown",
        data=st.session_state["draft"],
        file_name="proposition-cadrage.md",
        mime="text/markdown",
    )
