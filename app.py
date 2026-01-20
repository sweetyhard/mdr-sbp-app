import streamlit as st

# =========================
# AYARLAR (kolay özelleştir)
# =========================

WEIGHTS = {
    "Nosokomiyal / sağlık bakımı ilişkili": 2,
    "Son 90 günde antibiyotik kullanımı": 2,
    "Önceden MDR kolonizasyon/enfeksiyon öyküsü": 3,
    "Son 90 günde yatış / uzun yatış": 1,
    "İnvaziv cihaz/girişim (SVK, TIPS, sık işlem vb.)": 1,
    "İleri karaciğer yetmezliği (Child C / MELD yüksek)": 1,
    "Kinolon profilaksisi (norfloksasin/sipro vb.)": 1,
}

# Risk eşikleri (pratik): 0-2 düşük, 3-5 orta, >=6 yüksek
LOW_MAX = 2
MED_MAX = 5

DISCLAIMER = (
    "Bu araç **rehber-uyumlu pratik risk faktörü yaklaşımı** ile MDR olasılığını stratifiye eder. "
    "**Evrensel, tek bir doğrulanmış “MDR skoru” formülü değildir.** "
    "Kurum florası/direnç verisi ve klinik yargı esastır."
)


def risk_category(score: int) -> str:
    if score <= LOW_MAX:
        return "Düşük MDR riski"
    if score <= MED_MAX:
        return "Orta MDR riski"
    return "Yüksek MDR riski"


def empiric_frame(category: str) -> str:
    # Bu “öneri” değil; karar çerçevesi. Yerel direnç + klinik tablo belirleyicidir.
    if category == "Düşük MDR riski":
        return (
            "Toplum kökenli SBP gibi düşün.\n\n"
            "- Sık kullanılan ampirik çerçeve: **3. kuşak sefalosporin** (örn. seftriakson/seftazidim)\n"
            "- Kültür/duyarlılık gelince **daralt (de-eskalasyon)**\n"
        )
    if category == "Orta MDR riski":
        return (
            "MDR olasılığı anlamlı. Kurum direnç verisini göz önünde bulundur.\n\n"
            "- Sık kullanılan çerçeve: **piperasilin-tazobaktam** gibi geniş spektrum\n"
            "- ESBL/MDR şüphesi belirginse **karbapenem** gerekliliğini değerlendir\n"
            "- 48 saatte klinik + (gerekirse) kontrol parasentez ile yanıt değerlendir\n"
        )
    return (
        "MDR olasılığı yüksek. İlk saatlerde daha geniş kapsama gerekebilir.\n\n"
        "- ESBL riski yüksekse: **karbapenem temelli** yaklaşım sık kullanılır\n"
        "- Dirençli Gram+ (MRSA/VRE) riski seçilmiş hastada ek kapsama gerektirebilir\n"
        "- 48 saatte yanıt yoksa: **direnç / sekonder peritonit / fungal peritonit** yeniden değerlendir\n        "
        "- Kültür gelince **mutlaka daralt (de-eskalasyon)**\n"
    )


def build_contributions(selected: dict) -> tuple[int, list[tuple[str, int]]]:
    items = []
    total = 0
    for k, w in WEIGHTS.items():
        v = selected.get(k, False)
        pts = w if v else 0
        items.append((k, pts))
        total += pts
    return total, items


# =========================
# UI
# =========================

st.set_page_config(page_title="SBP MDR Skoru (Mini)", layout="centered")

st.title("SBP için MDR Risk Skoru (Mini)")
st.caption(DISCLAIMER)

with st.expander("Skor mantığı (kısaca)", expanded=False):
    st.markdown(
        """
- Amaç: SBP’de **MDR etken olasılığını** hızlı risk faktörü puanlamasıyla tahmin etmek.
- Bu skor **ampirik antibiyotik spektrumunu** (dar vs geniş) düşünmede yardımcı olur.
- **Kültür/duyarlılık gelince daraltma (de-eskalasyon)** ve **48 saat yanıt değerlendirmesi** esastır.
"""
    )

st.subheader("Risk faktörlerini seç")
selected = {}
for factor, weight in WEIGHTS.items():
    selected[factor] = st.checkbox(f"{factor}  (+{weight})", value=False)

score, contributions = build_contributions(selected)
category = risk_category(score)

st.divider()

col1, col2, col3 = st.columns(3)
col1.metric("Toplam Puan", f"{score}")
col2.metric("Risk Sınıfı", category)
col3.metric("Eşikler", f"0–{LOW_MAX} / {LOW_MAX+1}–{MED_MAX} / ≥{MED_MAX+1}")

st.markdown("### Puan dökümü")
for name, pts in contributions:
    if pts > 0:
        st.write(f"✅ {name}: **{pts}**")
    else:
        st.write(f"— {name}: 0")

st.markdown("### Ampirik tedavi çerçevesi")
st.info(empiric_frame(category))

st.markdown("### Klinik hatırlatmalar")
st.markdown(
    """
- **Asit PMN ≥250/mm³** ise gecikmeden tedavi başla.
- Uygun hastada **IV albümin** endikasyonunu değerlendir.
- **48 saatte yanıt yoksa:** direnç / sekonder peritonit / fungal peritonit olasılığını yeniden değerlendir.
- Kültür/duyarlılık gelince **de-eskalasyon** yap.
"""
)

st.divider()
with st.expander("Ağırlıkları ve eşikleri düzenleme", expanded=False):
    st.markdown(
        f"""
- Ağırlıklar `WEIGHTS` sözlüğünde.
- Eşikler `LOW_MAX={LOW_MAX}` ve `MED_MAX={MED_MAX}`.
- Kurum florası/direnç durumuna göre ayarlamak mantıklı.
"""
    )
