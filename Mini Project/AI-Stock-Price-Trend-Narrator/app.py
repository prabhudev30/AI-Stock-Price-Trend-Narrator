from __future__ import annotations
import os
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from dotenv import load_dotenv

from src.validation import validate_stock_data, DataValidationError
from src.analytics import calculate_indicators, summarize_period, biggest_moves
from src.groq_client import generate_narrative, generate_comparison, generate_term_explanation
from src.safety import validate_narrative
from src.ai_assistant import answer_question
from src.ai_errors import format_ai_error
from src.global_market_data import get_catalog, load_stock_history

load_dotenv()
st.set_page_config(page_title="Stock Trend Narrator", page_icon="📈", layout="wide")


st.markdown("""
<style>
/* ===== STOCK PRICE TREND NARRATOR: DARK FINANCIAL DASHBOARD ===== */

:root {
    color-scheme: dark;
}

.stApp {
    background:
        radial-gradient(ellipse at 12% 8%, rgba(0, 145, 255, .19), transparent 34%),
        radial-gradient(ellipse at 88% 20%, rgba(0, 225, 255, .10), transparent 30%),
        linear-gradient(135deg, #050d1b 0%, #0a1830 48%, #071426 100%);
    color: #e8f2ff;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.8rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #09172b 0%, #0b203b 100%);
    border-right: 1px solid rgba(0, 210, 255, .22);
}

[data-testid="stSidebar"] > div:first-child {
    background: transparent;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #eaf7ff;
}

.hero {
    padding: 1.8rem 2rem;
    border-radius: 20px;
    background:
        radial-gradient(circle at 85% 20%, rgba(0, 225, 255, .22), transparent 34%),
        linear-gradient(115deg, #102a4b, #123c68 55%, #075078);
    color: white;
    margin-bottom: 1.3rem;
    border: 1px solid rgba(81, 213, 255, .36);
    box-shadow: 0 12px 38px rgba(0, 0, 0, .28);
}

.hero h1 {
    color: #ffffff;
    margin: 0 0 .55rem 0;
    font-size: 2.25rem;
    font-weight: 750;
    letter-spacing: -.7px;
}

.hero p {
    color: #c8eaff;
    margin: 0;
    font-size: 1.02rem;
}

.notice {
    padding: .9rem 1.1rem;
    border-radius: 12px;
    background: rgba(20, 43, 67, .88);
    border: 1px solid rgba(255, 190, 70, .35);
    border-left: 4px solid #f4b942;
    color: #ffe5a8;
    margin-bottom: 1.5rem;
}

/* Headings */
h1, h2, h3 {
    color: #eaf6ff;
}

h2, h3 {
    letter-spacing: -.25px;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stCaptionContainer"] {
    color: #b8cbe0;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, rgba(19, 48, 78, .92), rgba(10, 29, 51, .94));
    border: 1px solid rgba(0, 205, 255, .25);
    border-radius: 16px;
    padding: 17px 19px;
    box-shadow: 0 8px 25px rgba(0, 0, 0, .20);
    transition: border-color .2s ease, transform .2s ease;
}

[data-testid="stMetric"]:hover {
    border-color: rgba(0, 225, 255, .65);
    transform: translateY(-2px);
}

[data-testid="stMetricLabel"] {
    color: #a9c8e5;
}

[data-testid="stMetricValue"] {
    color: #ffffff;
    font-weight: 750;
}

/* Buttons */
.stButton > button {
    border-radius: 11px;
    border: 1px solid rgba(0, 220, 255, .48);
    background: linear-gradient(110deg, #087da8, #0755a0);
    color: white;
    font-weight: 650;
    padding: .55rem 1.1rem;
    transition: all .2s ease;
    box-shadow: 0 5px 18px rgba(0, 125, 190, .18);
}

.stButton > button:hover {
    border-color: #69eaff;
    background: linear-gradient(110deg, #079bc2, #0872c8);
    color: white;
    transform: translateY(-1px);
}

/* Inputs and selectors */
.stSelectbox label,
.stDateInput label,
.stFileUploader label,
.stTextInput label {
    color: #d8eaff;
    font-weight: 600;
}

[data-baseweb="select"] > div,
[data-baseweb="input"] > div,
[data-testid="stDateInput"] input,
[data-testid="stChatInput"] textarea {
    background: #102640;
    border-color: rgba(105, 190, 235, .35);
    color: #f2f8ff;
    border-radius: 10px;
}

/* Tables and dataframes */
[data-testid="stDataFrame"],
[data-testid="stTable"] {
    border: 1px solid rgba(70, 170, 220, .25);
    border-radius: 13px;
    overflow: hidden;
}

/* Expanders and chat */
[data-testid="stExpander"] {
    background: rgba(13, 34, 57, .76);
    border: 1px solid rgba(0, 195, 245, .24);
    border-radius: 13px;
}

[data-testid="stChatMessage"] {
    background: rgba(15, 40, 66, .75);
    border: 1px solid rgba(70, 180, 225, .18);
    border-radius: 14px;
    padding: .8rem;
}

/* Chart panels */
[data-testid="stPlotlyChart"] {
    background: rgba(10, 27, 47, .55);
    border: 1px solid rgba(0, 195, 245, .20);
    border-radius: 15px;
    padding: 7px;
}

/* Dividers and links */
hr {
    border-color: rgba(105, 190, 235, .20);
}

a {
    color: #51dfff !important;
}

/* Small lightning-bolt cursor */
* {
    cursor: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='32' height='32' viewBox='0 0 32 32'%3E%3Cpath d='M18 2L7 18h8l-2 12 12-17h-8z' fill='%2300e5ff' stroke='%230b2545' stroke-width='1.5'/%3E%3C/svg%3E") 8 2, auto;
}

input, textarea, [contenteditable="true"] {
    cursor: text !important;
}

@media (max-width: 768px) {
    .block-container {
        padding: 1rem 1rem 2rem;
    }

    .hero {
        padding: 1.25rem;
    }

    .hero h1 {
        font-size: 1.65rem;
    }
}

/* ===== VISIBLE ASK AI CHAT INPUT ===== */
[data-testid="stChatInput"] {
    background: #000000 !important;
    border: 1.5px solid rgba(0, 220, 255, .72) !important;
    border-radius: 16px !important;
    box-shadow: 0 0 18px rgba(0, 195, 255, .16) !important;
    padding: 5px !important;
}

[data-testid="stChatInput"]:focus-within {
    border-color: #42e8ff !important;
    box-shadow: 0 0 0 2px rgba(0, 220, 255, .18),
                0 0 24px rgba(0, 195, 255, .30) !important;
}

[data-testid="stChatInput"] textarea {
    color: #ffffff !important;
    background: transparent !important;
    caret-color: #42e8ff !important;
    font-size: 1rem !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #b9d6ed !important;
    opacity: 1 !important;
}

[data-testid="stChatInput"] button {
    color: #42e8ff !important;
}

</style>
<div class="hero">
<h1>📈 Stock Price Trend Narrator</h1>
<p>Historical market-data exploration, explained in plain language.</p>
</div>
<div class="notice"><b>For learning only — not investment advice.</b>
This application does not recommend securities or predict future prices.</div>
""", unsafe_allow_html=True)

def load_sample():
    return pd.read_csv(Path(__file__).parent / "data" / "stock_prices.csv")

with st.sidebar:
    st.header("Data source")
    source = st.selectbox(
        "Choose dataset",
        ["Global historical dataset", "Included sample dataset", "Upload CSV"],
    )

    uploaded = None
    if source == "Upload CSV":
        uploaded = st.file_uploader("Upload stock_prices.csv", type=["csv"])
        st.caption("Required: date, symbol, open, high, low, close, volume")

try:
    if source == "Global historical dataset":
        catalog = get_catalog()
        countries = sorted(catalog["Country"].dropna().unique().tolist())
        selected_country = st.sidebar.selectbox("Country", countries)

        country_data = catalog[catalog["Country"] == selected_country]
        exchanges = sorted(country_data["Exchange"].dropna().unique().tolist())
        selected_exchange = st.sidebar.selectbox("Exchange", exchanges)

        exchange_data = country_data[country_data["Exchange"] == selected_exchange]
        symbols_available = sorted(exchange_data["Symbol"].dropna().unique().tolist())
        selected_global_symbol = st.sidebar.selectbox("Stock symbol", symbols_available)

        raw = load_stock_history(
            selected_country, selected_exchange, selected_global_symbol
        )
        st.caption(
            f"Historical source: {selected_country} / {selected_exchange} / "
            f"{selected_global_symbol}. This dataset is historical, not live."
        )
    elif source == "Included sample dataset":
        raw = load_sample()
    else:
        if uploaded is None:
            st.info("Upload a CSV file to begin.")
            st.stop()
        raw = pd.read_csv(uploaded)

    data = validate_stock_data(raw, min_rows=1)
    if len(data) < 250:
        st.warning(
            f"The assignment recommends at least 250 rows. "
            f"Current dataset: {len(data):,} rows."
        )
    st.success(
        f"Validated {len(data):,} rows across "
        f"{data['symbol'].nunique():,} symbol(s)."
    )
except (DataValidationError, pd.errors.ParserError, UnicodeDecodeError) as exc:
    st.error(f"Data validation failed: {exc}")
    st.stop()
except Exception as exc:
    st.error(f"Could not load the dataset: {exc}")
    st.stop()


    st.error(f"Could not load the dataset: {exc}")
    st.stop()

data = calculate_indicators(data)
symbols = sorted(data["symbol"].dropna().unique().tolist())
if not symbols:
    st.error("No valid stock symbols were found.")
    st.stop()

st.subheader("Dataset preview")
st.dataframe(data.head(12), use_container_width=True, hide_index=True)

c1, c2, c3 = st.columns(3)
c1.metric("Trading records", f"{len(data):,}")
c2.metric("Symbols", len(symbols))
c3.metric("Date coverage", f"{data['date'].min():%d %b %Y} – {data['date'].max():%d %b %Y}")

st.divider()
st.subheader("Historical analysis")
if source == "Global historical dataset":
    selected_symbol = selected_global_symbol
    st.caption(
        f"Selected company: {exchange_data.loc[exchange_data['Symbol'] == selected_global_symbol, 'Company'].iloc[0]} "
        f"({selected_global_symbol}) ? {selected_exchange}, {selected_country}"
    )
else:
    selected_symbol = st.selectbox("Select stock symbol", symbols)
symbol_data = data[data["symbol"] == selected_symbol].copy()
min_date = symbol_data["date"].min().date()
max_date = symbol_data["date"].max().date()
date_range = st.date_input("Select date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range

period = symbol_data[
    (symbol_data["date"].dt.date >= start_date) &
    (symbol_data["date"].dt.date <= end_date)
].copy()

if period.empty:
    st.warning("No trading days exist in the selected date range. Choose another range.")
    st.stop()

stats = summarize_period(period)

company_name = ""
currency = ""
country_name = ""
exchange_name = ""

if source == "Global historical dataset":
    company_name = str(exchange_data.loc[
        exchange_data["Symbol"] == selected_global_symbol, "Company"
    ].iloc[0])
    currency = str(exchange_data.loc[
        exchange_data["Symbol"] == selected_global_symbol, "Currency"
    ].iloc[0])
    country_name = selected_country
    exchange_name = selected_exchange

market_context = f"""
Selected stock: {selected_symbol}
Company: {company_name or "Not supplied"}
Country: {country_name or "Not supplied"}
Exchange: {exchange_name or "Not supplied"}
Currency: {currency or "Not supplied"}
Data period: {start_date} to {end_date}
Records in selected period: {len(period)}
Period change: {stats["period_change_pct"]:.2f}%
Last closing price: {stats["last_close"]}
Daily return volatility: {stats["daily_return_volatility_pct"]}
Average trading volume: {stats["average_volume"]}
Data type: Historical data only; not live market data.
Use these figures as the verified context for questions about the selected stock.
Do not present them as current live prices or make investment recommendations.
"""
ranking_period = data.loc[
    (data["date"].dt.date >= start_date)
    & (data["date"].dt.date <= end_date)
].sort_values(["symbol", "date"])

ranking = ranking_period.groupby("symbol", as_index=False).agg(
    first_close=("close", "first"),
    last_close=("close", "last"),
    first_date=("date", "first"),
    last_date=("date", "last"),
    records=("close", "size"),
)

if "company" in ranking_period.columns:
    companies = ranking_period.groupby("symbol", as_index=False).agg(
        company=("company", "first")
    )
    ranking = ranking.merge(companies, on="symbol", how="left")
else:
    ranking["company"] = "Not supplied"

ranking = ranking[ranking["first_close"] > 0].copy()
ranking["period_change_pct"] = (
    (ranking["last_close"] - ranking["first_close"])
    / ranking["first_close"] * 100
)
ranking = ranking.sort_values("period_change_pct", ascending=False)

ranking_context = ranking.head(10).to_string(index=False)

# Compact daily gain/loss context for the AI assistant.
# Previous closes are calculated per symbol and exchange from the full dataset
# before applying the selected date range.
daily_group_columns = ["symbol"]
if "exchange" in data.columns:
    daily_group_columns.insert(0, "exchange")

daily_context = data.sort_values(daily_group_columns + ["date"]).copy()
daily_group_key = (
    daily_group_columns[0]
    if len(daily_group_columns) == 1
    else daily_group_columns
)
daily_context["previous_close"] = (
    daily_context.groupby(daily_group_key, sort=False)["close"].shift(1)
)

daily_context = daily_context.loc[
    (daily_context["date"].dt.date >= start_date)
    & (daily_context["date"].dt.date <= end_date)
].dropna(subset=["daily_return_pct", "previous_close"]).copy()

daily_columns = ["date", "symbol", "previous_close", "close", "daily_return_pct"]
if "exchange" in daily_context.columns:
    daily_columns.insert(2, "exchange")

if daily_context.empty:
    daily_gainers_context = "No eligible daily return records."
    daily_losers_context = "No eligible daily return records."
else:
    daily_gainers = daily_context.nlargest(5, "daily_return_pct")
    daily_losers = daily_context.nsmallest(5, "daily_return_pct")

    daily_gainers_context = daily_gainers[daily_columns].round(
        {"previous_close": 2, "close": 2, "daily_return_pct": 4}
    ).to_string(index=False)

    daily_losers_context = daily_losers[daily_columns].round(
        {"previous_close": 2, "close": 2, "daily_return_pct": 4}
    ).to_string(index=False)

market_context += f"""

Historical stock ranking for the selected date range:
Number of symbols available for ranking: {len(ranking)}
Ranking (highest percentage change first):
{ranking_context}

Top 5 single-day gains in the selected date range:
{daily_gainers_context}

Top 5 single-day losses in the selected date range:
{daily_losers_context}

Daily return formula: (current close / previous close - 1) * 100.
These are the five largest recorded gains and losses in the loaded data,
not a prediction or investment recommendation. Distinguish single-day
movement from overall period change.

Ranking limitation: This ranking uses only symbols present in the loaded data.
"""

m1, m2, m3, m4 = st.columns(4)
m1.metric("Period change", f"{stats['period_change_pct']:+.2f}%")
m2.metric("Last close", f"{stats['last_close']:,.2f}")
m3.metric("Daily volatility", "N/A" if stats["daily_return_volatility_pct"] is None else f"{stats['daily_return_volatility_pct']:.2f}%")
m4.metric("Average volume", f"{stats['average_volume']:,.0f}")

fig = go.Figure()
fig.add_trace(go.Scatter(x=period["date"], y=period["close"], name="Closing price", mode="lines"))
fig.add_trace(go.Scatter(x=period["date"], y=period["ma_20"], name="20-day moving average", mode="lines"))
fig.update_layout(title=f"{selected_symbol} — historical closing price", xaxis_title="Date",
                  yaxis_title="Price", template="plotly_white", hovermode="x unified",
                  legend=dict(orientation="h", y=1.12))
st.plotly_chart(fig, use_container_width=True)

with st.expander("Calculated statistics", expanded=True):
    st.dataframe(pd.DataFrame([stats]), use_container_width=True, hide_index=True)

st.subheader("Biggest historical daily moves")
moves = biggest_moves(period, 5)
if moves.empty:
    st.info("Not enough consecutive observations to calculate daily moves.")
else:
    st.dataframe(moves[["date", "symbol", "close", "daily_return_pct", "volume"]],
                 use_container_width=True, hide_index=True)

st.subheader("AI trend narration")
st.caption("Only a compact statistics summary is sent to Groq; the uploaded CSV is not sent.")
if st.button("Generate historical explanation", type="primary"):
    with st.spinner("Generating a historical explanation…"):
        try:
            narrative = generate_narrative(stats, selected_symbol)
            valid, result = validate_narrative(narrative)
            if valid:
                st.markdown(result)
            else:
                st.error(result + " Please retry or inspect the statistics directly.")
        except Exception as exc:
            st.error(f"AI service unavailable: {format_ai_error(exc)}")
            st.info("Your calculated charts and statistics remain available without the AI service.")

st.subheader("Compare two symbols")
if source == "Global historical dataset" or len(symbols) < 2:
    if source == "Global historical dataset":
        st.info("The global view currently analyzes one selected stock at a time. Use a multi-symbol CSV to compare stocks.")
    else:
        st.info("Upload data containing at least two symbols to enable comparison.")
else:
    left, right = st.columns(2)
    with left:
        symbol_a = st.selectbox("First symbol", symbols, index=0, key="symbol_a")
    with right:
        symbol_b = st.selectbox("Second symbol", symbols, index=1, key="symbol_b")
    if symbol_a == symbol_b:
        st.warning("Choose two different symbols for comparison.")
    else:
        comparison = []
        for sym in [symbol_a, symbol_b]:
            sub = data[data["symbol"] == sym]
            sub = sub[(sub["date"].dt.date >= start_date) & (sub["date"].dt.date <= end_date)]
            comparison.append({"symbol": sym, **summarize_period(sub)} if not sub.empty else {"symbol": sym, "rows": 0})
        st.dataframe(pd.DataFrame(comparison), use_container_width=True, hide_index=True)
        if not all(item.get("rows", 0) > 0 for item in comparison):
            st.warning("Both symbols need trading data in the selected date range to generate an AI comparison.")
        elif st.button("Generate AI comparison", type="secondary"):
            try:
                narrative = generate_comparison(
                    summarize_period(data[(data["symbol"] == symbol_a) & (data["date"].dt.date >= start_date) & (data["date"].dt.date <= end_date)]),
                    symbol_a,
                    summarize_period(data[(data["symbol"] == symbol_b) & (data["date"].dt.date >= start_date) & (data["date"].dt.date <= end_date)]),
                    symbol_b,
                )
                valid, result = validate_narrative(narrative)
                if valid:
                    st.markdown(result)
                else:
                    st.error(result)
            except Exception as exc:
                st.error(f"AI comparison unavailable: {format_ai_error(exc)}")

st.subheader("Learn the terminology")
term = st.selectbox("Choose a term", ["Moving average", "Volatility", "Daily return"])
if st.button("Explain this term"):
    try:
        explanation = generate_term_explanation(term)
        valid, result = validate_narrative(explanation)
        if valid:
            st.markdown(result)
        else:
            st.error(result)
    except Exception as exc:
        st.error(f"Term explanation unavailable: {format_ai_error(exc)}")

st.caption("Statistics are computed locally with Pandas. Historical patterns do not establish future performance.")


# GLOBAL_AI_ASSISTANT_SECTION
st.divider()
st.header("Ask AI Anything")
st.caption("Ask about Indian and US stocks, market concepts, historical trends and financial news. Live market data is not connected yet.")

if "assistant_messages" not in st.session_state:
    st.session_state.assistant_messages = []

for message in st.session_state.assistant_messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask about a stock, market trend or financial concept...")

if question:
    st.session_state.assistant_messages.append(
        {"role": "user", "content": question}
    )
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = answer_question(question, market_context=market_context)
                valid, result = validate_narrative(response)
                if valid:
                    st.markdown(result)
                    st.session_state.assistant_messages.append(
                        {"role": "assistant", "content": result}
                    )
                else:
                    st.warning(result)
            except Exception as exc:
                st.error(f"AI assistant unavailable: {format_ai_error(exc)}")
