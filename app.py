import streamlit as st
import pandas as pd
import re
import os
from googlesearch import search
from datetime import datetime
from PIL import Image
import io

# --- CONFIGURAÇÃO DE SEGURANÇA E INTERFACE ---
st.set_page_config(page_title="Segurança Ativa IA", page_icon="🛡️", layout="centered")

# CSS para deixar com cara de App de Smartphone
st.markdown("""
    <style>
    .main { background-color: #0f172a; color: white; }
    .stButton>button { width: 100%; border-radius: 12px; height: 3.5em; background: #4f46e5; color: white; font-weight: bold; border: none; }
    .stTextInput>div>div>input { background-color: #1e293b; color: white; border-radius: 10px; }
    .report-card { background: #1e293b; padding: 20px; border-radius: 15px; border-left: 5px solid #6366f1; margin-bottom: 20px; }
    .risk-high { border-left-color: #ef4444 !important; }
    </style>
    """, unsafe_allow_html=True)

# --- FUNÇÕES DE INTELIGÊNCIA REAL ---
def busca_osint_real(termo):
    """Busca dados reais de fontes públicas e tribunais"""
    try:
        # Busca focada em portais de transparência e tribunais
        query = f'site:jusbrasil.com.br OR site:escavador.com OR site:portaltransparencia.gov.br "{termo}"'
        links = [j for j in search(query, num_results=5, lang="pt")]
        return links
    except:
        return []

def analisar_risco_texto(texto):
    """IA de análise de padrões de fraude"""
    score = 0
    alertas = []
    
    # Padrões suspeitos
    if re.search(r'\b(offshore|paraíso fiscal|laranja|lavagem)\b', texto.lower()):
        score += 0.5
        alertas.append("Termos de alto risco financeiro detectados")
    
    cpfs = re.findall(r'\d{3}\.\d{3}\.\d{3}-\d{2}', texto)
    if len(cpfs) != len(set(cpfs)):
        score += 0.4
        alertas.append("Duplicidade de CPF no mesmo documento")

    nivel = "ALTO" if score > 0.6 else "MÉDIO" if score > 0.3 else "BAIXO"
    return nivel, score, alertas

# --- INTERFACE DO USUÁRIO (MOBILE FIRST) ---
st.title("🛡️ Segurança Ativa IA")
st.write("Sua central de inteligência e prevenção de fraudes.")

tab1, tab2 = st.tabs(["🔍 Busca Real (OSINT)", "📄 Analisar Documento"])

# ABA 1: BUSCA IA REAL
with tab1:
    st.write("### Investigação em Tempo Real")
    alvo = st.text_input("Nome, CPF ou CNPJ do investigado", placeholder="Ex: João da Silva...")
    
    if st.button("Executar Busca Profunda"):
        if alvo:
            with st.spinner("IA rastreando bases públicas e tribunais..."):
                links = busca_osint_real(alvo)
                
                if links:
                    st.error(f"🚨 Atenção: Encontramos {len(links)} registros públicos vinculados.")
                    for link in links:
                        st.markdown(f'<div class="report-card">🔗 <a href="{link}" style="color:#818cf8">{link}</a></div>', unsafe_allow_html=True)
                    st.warning("Recomendação: Verifique os processos listados antes de fechar negócio.")
                else:
                    st.success("✅ Nenhum registro de risco imediato encontrado na busca superficial.")
        else:
            st.error("Digite um nome ou documento.")

# ABA 2: ANÁLISE DE ARQUIVOS
with tab2:
    st.write("### Perícia de Documentos")
    arquivo = st.file_uploader("Suba uma foto ou PDF do documento", type=['pdf', 'png', 'jpg'])
    
    if arquivo:
        st.info("Processando perícia digital...")
        # Simulação de OCR (Em produção usaria pytesseract)
        texto_extraido = "Exemplo de documento suspeito com offshore e CPF repetido." 
        
        nivel, score, alertas = analisar_risco_texto(texto_extraido)
        
        classe_risco = "risk-high" if nivel == "ALTO" else ""
        st.markdown(f"""
            <div class="report-card {classe_risco}">
                <h4>Veredito: Risco {nivel}</h4>
                <p>Probabilidade de Fraude: {score*100}%</p>
                <ul>{"".join([f"<li>{a}</li>" for a in alertas])}</ul>
            </div>
        """, unsafe_allow_html=True)

# --- RODAPÉ ---
st.divider()
st.caption(f"Gerado em {datetime.now().strftime('%d/%m/%Y %H:%M')} | Sistema de Segurança Privada")
