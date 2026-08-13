from datetime import datetime

import requests
import streamlit as st

try:
    from streamlit_autorefresh import st_autorefresh
except ImportError:  # pragma: no cover
    st_autorefresh = None

CURRENCY_OPTIONS = ["USD", "JPY", "CNY"]
API_URL = "https://open.er-api.com/v6/latest/KRW"


@st.cache_data(ttl=30)
def fetch_exchange_rates():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    if data.get("result") != "success":
        raise ValueError("환율 API 응답이 올바르지 않습니다.")

    return data.get("rates", {})


def format_currency_value(currency: str, rate: float) -> str:
    krw_per_unit = 1 / rate
    return f"1 {currency} = {krw_per_unit:,.2f} KRW"


st.set_page_config(page_title="실시간 환율 조회", page_icon="💱", layout="centered")

if st_autorefresh is not None:
    st_autorefresh(interval=30000, key="exchange_refresh")
else:
    st.warning("자동 새로고침을 사용하려면 `pip install streamlit-autorefresh` 를 실행하세요.")

st.title("💱 실시간 환율 조회")
st.caption("USD, JPY, CNY 중 하나를 선택하면 30초마다 최신 환율을 자동 갱신합니다.")

currency = st.selectbox("통화를 선택하세요", CURRENCY_OPTIONS, index=0)
refresh_btn = st.button("지금 새로고침")

if refresh_btn:
    st.cache_data.clear()

try:
    rates = fetch_exchange_rates()
    rate = rates.get(currency)
    if rate is None:
        raise ValueError(f"{currency} 환율 정보를 찾을 수 없습니다.")

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    krw_per_unit = 1 / rate

    st.subheader(f"{currency} 환율")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("현재 환율", f"{rate:,.6f} ({currency}/KRW)")
    with col2:
        st.metric("원화 환산", f"{krw_per_unit:,.2f} KRW")

    st.info(f"조회 시각: {now} | 다음 갱신은 30초 후")
    st.write(f"- 1 KRW = {rate:.6f} {currency}")
    st.write(f"- {format_currency_value(currency, rate)}")
except Exception as exc:
    st.error(f"환율을 불러오지 못했습니다: {exc}")
