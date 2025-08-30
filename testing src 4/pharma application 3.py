# pharma_dashboard_main.py – Updated 2025‑06‑17
"""
• Restore original sidebar width & 13 px font‑size
• Prevent line‑wrap in sidebar labels (Demand Forecasting, Expiry Alerts, etc.)
• Maintain equal‑height cards for Feature Highlights
"""

import streamlit as st
from PIL import Image

# ========== PAGE CONFIG ==========
st.set_page_config(
    page_title="Pharma Inventory Dashboard",
    layout="wide",
    page_icon="https://cdn-icons-png.flaticon.com/512/2674/2674693.png"
)

# ========== CUSTOM CSS ==========
st.markdown("""
    <style>
        /* Hide default Streamlit branding */
        #MainMenu, footer {visibility: hidden;}

        /* ---------- SIDEBAR ---------- */
        section[data-testid="stSidebar"] > div:first-child { width: 220px; }   /* original width */

        /* Dark background bar (keep if you like) */
        .css-1d391kg { background-color: #0D1B2A !important; }

        /* Original sidebar font‑size + keep each label on ONE line */
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] div[role="radiogroup"] > div {
            font-size: 13px !important;        /* original size */
            line-height: 1.3em;
            white-space: nowrap;               /* <‑‑ no wrapping */
        }

        /* ---------- GLOBAL TYPOGRAPHY & COLORS ---------- */
        body { font-family: 'Segoe UI', sans-serif; background-color: #f4f6f8; }
        h1  { font-size: 26px !important; }
        h2, h3 { font-size: 20px !important; color: #0D1B2A; }
        h4     { font-size: 16px !important; color: #0D1B2A; }

        /* Metric boxes */
        .metric-box  { background-color: #e2ebf6; padding: 18px; border-radius: 12px;
                       text-align: center; min-height: 120px; }
        .metric-value{ font-size: 22px; color: #0A84FF; font-weight: bold; }
        .metric-label{ font-size: 13px; color: #333; }

        /* Feature / info cards */
        .card        { background-color: #ffffff; padding: 18px; border-radius: 12px;
                       box-shadow: 2px 2px 12px rgba(0,0,0,0.04); margin-bottom: 20px;
                       color: #1a1a1a;

                       /* equal‑height trick */
                       display: flex; flex-direction: column; justify-content: space-between;
                       height: 230px;                       /* identical height */
        }
    </style>
""", unsafe_allow_html=True)

# ========== HEADER ==========
col1, col2 = st.columns([0.1, 0.9])
with col1:
    st.image("https://cdn-icons-png.flaticon.com/512/4342/4342307.png", width=52)
with col2:
    st.markdown(
        "<h1 style='margin-bottom:5px;'>Pharmaceutical Inventory Management System</h1>",
        unsafe_allow_html=True
    )
    st.caption("Powered by POL, Streamlit & Python")

st.markdown("---")

# ========== SIDEBAR NAVIGATION ==========
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3774/3774299.png", width=100)
    st.header("📊 Dashboard Menu")
    selected = st.radio("Go to", [
        "🏠 Home",
        "📈 Demand Forecasting",
        "⚠️ Stockout Alerts",
        "⏳ Expiry Alerts",
        "🛒 Auto Reordering",
        "📍 Multi-Location Optimization",
        "📊 Smart Analytics",
        "🏥 ERP Integration",
        "🦠 Disease-Aware Demand Adjustment",

    ])
    st.markdown("---")
    st.write("🔐 Logged in as: `Admin`")
    
    
    

# ========== HOME PAGE ==========
if selected == "🏠 Home":
    st.subheader("Welcome to the Pharma Dashboard 👋")

    st.markdown("""
        This AI‑powered platform helps pharmaceutical companies and retailers manage their inventory
        efficiently. Explore real‑time demand forecasting, stockout alerts, expiry tracking, and much more.
    """)

    st.markdown("### 🔧 System Overview")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="metric-box">
            <div class="metric-value">125+</div>
            <div class="metric-label">Medicines Tracked</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-box">
            <div class="metric-value">5</div>
            <div class="metric-label">Warehouses Connected</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-box">
            <div class="metric-value">98.5%</div>
            <div class="metric-label">Forecast Accuracy</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 🔍 Feature Highlights")

    fcol1, fcol2 = st.columns(2)
    with fcol1:
        st.markdown("""
        <div class="card">
            <h3>📈 Demand Forecasting</h3>
            <p style='font-size:14px;'>
                Predict future demand using historical sales, seasonal trends, and AI models.
                Helps prevent under‑stock and over‑stock scenarios.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with fcol2:
        st.markdown("""
        <div class="card">
            <h3>⚠️ Stockout Alerts</h3>
            <p style='font-size:14px;'>
                Real‑time alerts when critical medicines are running low, enabling proactive action
                to maintain patient care.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        
# next part 2 from here

# ========================= CONTINUED CODE =========================

    st.markdown("### 🧠 AI-Powered Modules")

    fcol3, fcol4 = st.columns(2)

    with fcol3:
        st.markdown("""
        <div class="card">
        <h3>⏳ Expiry Alert System</h3>
        <p>Track expiry dates of all medicines. Get notified in advance to clear or replace soon-to-expire inventory.</p>
        </div>
        """, unsafe_allow_html=True)

    with fcol4:
        st.markdown("""
        <div class="card">
        <h3>🛒 Auto Reordering System</h3>
        <p>Automatically generate purchase orders when inventory hits reorder level. Integrated with suppliers and warehouses.</p>
        </div>
        """, unsafe_allow_html=True)

    fcol5, fcol6 = st.columns(2)

    with fcol5:
        st.markdown("""
        <div class="card">
        <h3>📍 Multi-Location Optimization</h3>
        <p>Balance stock across multiple warehouses. Smart transfers based on local demand and availability.</p>
        </div>
        """, unsafe_allow_html=True)

    with fcol6:
        st.markdown("""
        <div class="card">
        <h3>📊 Billing & Sales Analytics</h3>
        <p>Analyze sales performance, billing trends, and revenue insights across all branches and stores.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ========== NOTIFICATIONS ==========
    st.markdown("### 🔔 Today's Notifications")

    ncol1, ncol2 = st.columns(2)
    with ncol1:
        st.success("✅ Order #5473 has been shipped to Main Warehouse.")
        st.warning("⚠️ Paracetamol (Batch P45) will expire in 12 days.")
        st.error("❌ Stockout Risk: Azithromycin is below safety stock in 2 locations.")
    with ncol2:
        st.info("ℹ️ New demand forecast model deployed successfully.")
        st.success("✅ All systems operational because its important.")
        st.warning("⚠️ Ibuprofen reorder delayed due to supplier issue.")

    st.markdown("---")

    # ========== DAILY INSIGHTS / CHART PLACEHOLDER ==========
    st.markdown("### 📅 Daily Inventory Snapshot")

    chart_col1, chart_col2 = st.columns(2)

    with chart_col1:
        st.markdown("#### 🧪 Medicine Category Distribution")
        st.markdown("*(Pie Chart Placeholder)*")
        st.pyplot()  # In real use: matplotlib/seaborn pie chart or use plotly

    with chart_col2:
        st.markdown("#### 📉 Sales Trend (Last 7 Days)")
        st.markdown("*(Line Chart Placeholder)*")
        st.line_chart([50, 80, 65, 90, 120, 110, 95])

    st.markdown("---")

    # ========== FOOTER ==========
    st.markdown("""
        <div style='text-align: center; padding: 20px; font-size: 13px; color: #888;'>
            © 2025 Rubicon Research Pvt. Ltd. | Built with ❤️ using Streamlit
        </div>
    """, unsafe_allow_html=True)

    
# next part 3 are from here
def load_dashboard():
    st.markdown("### 📊 Welcome to the Pharmaceutical Management Dashboard")
    st.markdown("Select a module from the left sidebar to get started.")


def render_header(title, icon="💊"):
    st.markdown(f"""
        <h2 style='text-align: left; color: #1E90FF;'>{icon} {title}</h2>
        <hr style="border: 1px solid #DDD;">
    """, unsafe_allow_html=True)

# ========== Success / Info / Error Alerts ==========
def alert_box(msg, type="info"):
    if type == "success":
        st.success(msg)
    elif type == "error":
        st.error(msg)
    elif type == "warning":
        st.warning(msg)
    else:
        st.info(msg)
    
    

# ──────────────────────────────────────────────────────────────────────────────
# DEMAND‑FORECASTING PAGE — drop straight into your dashboard modules file
# ──────────────────────────────────────────────────────────────────────────────
import os
import pathlib
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Default location of your pkl (adjust if you move it)
MODEL_DEFAULT_PATH = pathlib.Path(
    r"F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/src 2/random_forest_demand_forecasting.pkl"
)

# ─── Re‑usable helpers ───────────────────────────────────────────────────────
@st.cache_resource(show_spinner="🔄 Loading Random‑Forest model…")
def load_rf_model(pkl_path: pathlib.Path = MODEL_DEFAULT_PATH):
    """Load the trained Random‑Forest model (cached)."""
    if not pkl_path.is_file():
        raise FileNotFoundError(f"Model file not found at:\n{pkl_path}")
    return joblib.load(pkl_path)


def render_header(title: str, icon: str = "📈"):
    st.markdown(f"## {icon} {title}")


def preprocess(df: pd.DataFrame) -> tuple[pd.DataFrame, np.ndarray | None]:
    """Apply the same transformations used in training."""
    df = df.copy()

    # Dates → features
    df["Date"] = pd.to_datetime(df["Date"])
    df["Expiry Date"] = pd.to_datetime(df["Expiry Date"])
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Day"] = df["Date"].dt.day
    df["Weekday"] = df["Date"].dt.weekday
    df["Is_Weekend"] = (df["Weekday"] >= 5).astype(int)
    df["Days_To_Expiry"] = (df["Expiry Date"] - df["Date"]).dt.days
    df.drop(columns=["Date", "Expiry Date"], inplace=True)

    # Clean & impute
    df["Units Sold"] = df["Units Sold"].fillna(0)
    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df.dropna(inplace=True)

    # Ensure lag columns exist
    for lag in ["Lag_1", "Lag_2", "Rolling_3"]:
        if lag not in df.columns:
            df[lag] = 0

    # Min‑max scale numeric cols
    num_cols = [
        "Price",
        "Current Stock",
        "Days_To_Expiry",
        "Year",
        "Month",
        "Weekday",
        "Day",
        "Lag_1",
        "Lag_2",
        "Rolling_3",
    ]
    for c in num_cols:
        if c in df.columns:
            df[c] = (df[c] - df[c].min()) / (df[c].max() - df[c].min() + 1e-6)

    # Label / frequency / one‑hot encoding
    if "Medicine Name" in df.columns:
        df["Medicine_ID"] = pd.factorize(df["Medicine Name"])[0]
        df.drop(columns=["Medicine Name"], inplace=True)

    if "Region" in df.columns:
        freq = df["Region"].value_counts(normalize=True)
        df["Region_Encoded"] = df["Region"].map(freq)
        df.drop(columns=["Region"], inplace=True)

    for cat in ["Category", "Outbreak Indicator"]:
        if cat in df.columns:
            df = pd.get_dummies(df, columns=[cat], drop_first=True)

    # Booleans → ints
    bool_cols = df.select_dtypes("bool").columns
    df[bool_cols] = df[bool_cols].astype(int)

    # Split y / X
    y_true = df.pop("Units Sold").values if "Units Sold" in df.columns else None
    return df, y_true


# ─── Main page loader ────────────────────────────────────────────────────────
def load_forecasting():
    render_header("Demand Forecasting", "📈")

    # ── Model path override (optional) ──
    with st.expander("⚙️ Model settings", expanded=False):
        custom_pkl = st.text_input("Path to .pkl model (leave blank for default):", "")
    pkl_path = pathlib.Path(custom_pkl) if custom_pkl else MODEL_DEFAULT_PATH

    # Load model or fail fast
    try:
        model = load_rf_model(pkl_path)
    except Exception as e:
        st.error(f"🚫 Could not load model: {e}")
        st.stop()

    # ── Data upload ──
    file = st.file_uploader("📤 Upload CSV to forecast", type="csv", key="forecast_csv")
    if not file:
        st.info("Upload a CSV file to get predictions.")
        return

    df_raw = pd.read_csv(file)
    st.markdown("### 🖹 Uploaded Data (first 10 rows)")
    st.dataframe(df_raw.head(10))

    # ── Preprocess ──
    try:
        X, y_true = preprocess(df_raw)
    except Exception as e:
        st.error(f"Pre‑processing error: {e}")
        st.stop()

    # Align features with training columns
    for missing in [c for c in model.feature_names_in_ if c not in X.columns]:
        X[missing] = 0
    X = X[model.feature_names_in_]

    # ── Predict ──
    y_pred = model.predict(X)

    st.markdown("### 🔮 Forecast Results")
    out_df = pd.DataFrame({"Predicted Units Sold": y_pred})
    if y_true is not None:
        out_df["Actual Units Sold"] = y_true
    st.dataframe(out_df.head(10))

    # ── Metrics ──
    if y_true is not None:
        mae = mean_absolute_error(y_true, y_pred)
        rmse = np.sqrt(mean_squared_error(y_true, y_pred))
        r2 = r2_score(y_true, y_pred)
        m1, m2, m3 = st.columns(3)
        m1.metric("MAE", f"{mae:.2f}")
        m2.metric("RMSE", f"{rmse:.2f}")
        m3.metric("R²", f"{r2:.2f}")

        st.markdown("#### 📉 Actual vs Predicted (first 100 points)")
        fig, ax = plt.subplots(figsize=(10, 4))
        ax.plot(y_true[:100], label="Actual", marker="o")
        ax.plot(y_pred[:100], label="Predicted", marker="x")
        ax.legend()
        ax.grid(True)
        st.pyplot(fig)

    # ── Feature importances ──
    st.markdown("#### 🔍 Top‑10 Feature Importances")
    imp = model.feature_importances_
    top = np.argsort(imp)[-10:]
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    ax2.barh(range(len(top)), imp[top])
    ax2.set_yticks(range(len(top)))
    ax2.set_yticklabels([model.feature_names_in_[i] for i in top])
    st.pyplot(fig2)

    


import pandas as pd
import streamlit as st
from datetime import datetime

def load_expiry_alert():
    st.markdown("## ⏰ Expiry Alert System")
    st.write("Upload inventory data to identify medicines that are expiring soon, already expired, or currently safe.")

    uploaded_file = st.file_uploader("📁 Upload CSV with 'Expiry Date' column", type=["csv"], key="expiry_upload")

    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            df.columns = [c.strip() for c in df.columns]

            if "Expiry Date" not in df.columns:
                st.error("❌ Your file must contain a column named 'Expiry Date'.")
                return

            today = pd.to_datetime(datetime.today().date())
            df["Expiry Date"] = pd.to_datetime(df["Expiry Date"], errors="coerce")
            df["Days_To_Expiry"] = (df["Expiry Date"] - today).dt.days

            # Assign expiry status
            def expiry_label(days):
                if pd.isna(days):
                    return "❓ Unknown"
                elif days < 0:
                    return "🚫 Expired"
                elif days <= 7:
                    return "🔴 Critical (<7 days)"
                elif days <= 30:
                    return "🟠 Soon (<30 days)"
                else:
                    return "🟢 Safe"

            df["Expiry_Status"] = df["Days_To_Expiry"].apply(expiry_label)

            df.sort_values(by="Days_To_Expiry", inplace=True)

            # Display full inventory with colored status
            st.subheader("📋 Full Inventory Status")
            st.dataframe(
                df.style.applymap(
                    lambda v: "background-color: #ff4d4d; color: white" if v == "🚫 Expired" else
                              "background-color: #ffa94d; color: black" if "🔴" in v else
                              "background-color: #ffd966; color: black" if "🟠" in v else
                              "background-color: #b7eb8f; color: black" if "🟢" in v else "",
                    subset=["Expiry_Status"]
                )
            )

            # 🚫 Expired section
            expired_df = df[df["Expiry_Status"] == "🚫 Expired"]
            if not expired_df.empty:
                st.subheader("🚫 Expired Medicines")
                st.dataframe(expired_df)

            # ⚠️ Expiring Soon section
            soon_df = df[df["Expiry_Status"].isin(["🔴 Critical (<7 days)", "🟠 Soon (<30 days)"])]
            if not soon_df.empty:
                st.subheader("⚠️ Expiring Soon (within 30 days)")
                st.dataframe(soon_df)

                csv = soon_df.to_csv(index=False).encode("utf-8")
                st.download_button("⬇️ Download Expiring Soon CSV", csv, file_name="expiring_soon.csv", mime="text/csv")

            # 🟢 Safe section
            safe_df = df[df["Expiry_Status"] == "🟢 Safe"]
            if not safe_df.empty:
                st.subheader("✅ Safe Medicines (More than 30 days)")
                st.dataframe(safe_df)

        except Exception as e:
            st.error(f"❌ Error while processing file: {e}")
    else:
        st.info("📎 Upload a file to view expiry alerts.")


    

# ─────────────────────────────────────────────────────────────────────────────
# STOCK‑OUT RISK PREDICTOR  (cache‑safe + training‑script‑aligned)
# ─────────────────────────────────────────────────────────────────────────────

# ---------------------------------------------------------------------------
# 0)  Patch helper — add this near the top of your file
# ---------------------------------------------------------------------------
# ─────────────────────────────────────────────────────────────────────────────
# STOCK‑OUT RISK PREDICTOR  (patched for monotonic_cst + cache safe)
# ─────────────────────────────────────────────────────────────────────────────
import pathlib, joblib, streamlit as st
import pandas as pd, numpy as np
import matplotlib.pyplot as plt, seaborn as sns
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import classification_report, confusion_matrix

# ---------------------------------------------------------------------------
# 0) Patch helper – add dummy .monotonic_cst to every DecisionTree in RF
# ---------------------------------------------------------------------------
def fix_monotonic(model):
    """Older sklearn (<1.3) lacks .monotonic_cst; add it so pickles load OK."""
    try:
        for tree in model.estimators_:
            if not hasattr(tree, "monotonic_cst"):
                tree.monotonic_cst = None
    except AttributeError:
        pass
    return model

# ---------------------------------------------------------------------------
# 1) Helper to get file‑modified time (for cache busting)
# ---------------------------------------------------------------------------
def _mtime(path: pathlib.Path) -> float:
    return path.stat().st_mtime

# ---------------------------------------------------------------------------
# 2) Cached loaders (include mtime so cache invalidates on overwrite)
# ---------------------------------------------------------------------------
@st.cache_resource(show_spinner="🔄 Loading stock‑out model…")
def load_stockout_model(path: pathlib.Path, mtime: float):
    return fix_monotonic(joblib.load(path))          # <- patch applied here

@st.cache_resource(show_spinner="🔄 Loading label encoders…")
def load_encoders(path: pathlib.Path, mtime: float):
    enc = joblib.load(path)
    return enc if isinstance(enc, dict) else None

# ---------------------------------------------------------------------------
# 3) Preprocessing helper (matches training script)
# ---------------------------------------------------------------------------
def preprocess_stockout(df: pd.DataFrame, encoders: dict) -> pd.DataFrame:
    df = df.copy().fillna(method="ffill")
    df["Sales_Rate"]      = df["Daily_Sales"] / (df["Current_Stock"] + 1)
    df["Stock_Days_Left"] = df["Current_Stock"] / (df["Daily_Sales"] + 1)
    df["Outbreak_Indicator"] = df["Outbreak Indicator"].str.contains(
        "yes", case=False, na=False).astype(int)

    for col in ["Medicine Name", "Category", "Region"]:
        le = encoders[col]
        def safe_tr(val):
            val = str(val)
            if val not in le.classes_:
                le.classes_ = np.append(le.classes_, val)
            return le.transform([val])[0]
        df[col] = df[col].astype(str).apply(safe_tr)

    return df[[ "Medicine Name","Current_Stock","Daily_Sales","Lead_Time_Days",
                "Reorder_Level","Sales_Rate","Stock_Days_Left",
                "Category","Region","Outbreak_Indicator" ]]

# ---------------------------------------------------------------------------
# 4) Main page loader
# ---------------------------------------------------------------------------
def load_stockout_alert():
    st.markdown("## 🚨 Stock‑Out Risk Predictor")

    MODEL_PATH = pathlib.Path(
        r"F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/testing src 4/stockout_predictor.pkl")
    ENC_PATH = pathlib.Path(
        r"F:/pol/Pharmaceutical Inventory Management Using Artificial Intelligence/testing src 4/label_encoders.pkl")

    csv_file = st.file_uploader("📁 Upload CSV to predict stock‑out risk", type="csv")
    if not csv_file:
        st.info("Upload a CSV file to continue.")
        return

    # load model & encoders with cache‑busting
    try:
        model    = load_stockout_model(MODEL_PATH, _mtime(MODEL_PATH))
        encoders = load_encoders(ENC_PATH, _mtime(ENC_PATH))
        if encoders is None:
            st.error("Encoders not found or invalid.")
            return
    except Exception as e:
        st.error(f"🚫 Error loading model/encoders: {e}")
        return

    # read csv
    df_raw = pd.read_csv(csv_file)
    required = ["Medicine Name","Current_Stock","Daily_Sales","Lead_Time_Days",
                "Reorder_Level","Category","Region","Outbreak Indicator"]
    if missing := [c for c in required if c not in df_raw.columns]:
        st.error("Missing columns: " + ", ".join(missing)); return

    # preprocess
    try:
        X = preprocess_stockout(df_raw, encoders)
    except Exception as e:
        st.error(f"Pre‑processing error: {e}"); return

    # predict
    try:
        y_pred  = model.predict(X)
        y_proba = model.predict_proba(X)[:,1]
    except Exception as e:
        st.error(f"❌ Model prediction error: {e}"); return

    # results
    df_out = df_raw.copy()
    df_out["Risk_Prob"] = y_proba.round(3)
    df_out["Stockout_Prediction"] = np.where(y_pred==1,"⚠️ Stock‑Out","✅ OK")

    st.subheader("📊 Prediction Results")
    st.dataframe(df_out.style.applymap(
        lambda v:"background-color:#ff4d4d;color:white" if v=="⚠️ Stock‑Out" else "",
        subset=["Stockout_Prediction"]))

    # importance chart
    st.markdown("### 🔍 Feature Importance (Top 12)")
    idx = np.argsort(model.feature_importances_)[-12:]
    fig, ax = plt.subplots(figsize=(6,4))
    ax.barh(range(len(idx)), model.feature_importances_[idx])
    ax.set_yticks(range(len(idx))); ax.set_yticklabels(X.columns[idx])
    st.pyplot(fig)

    # download
    st.download_button("⬇️ Download Predictions CSV",
                       df_out.to_csv(index=False).encode(),
                       "stockout_predictions.csv","text/csv")

    # confusion matrix if ground truth present
    if "Stockout_Alert" in df_out.columns:
        st.markdown("### 📐 Confusion Matrix & Classification Report")
        cm  = confusion_matrix(df_out["Stockout_Alert"], y_pred)
        st.code(classification_report(df_out["Stockout_Alert"], y_pred, zero_division=0))
        fig2, ax2 = plt.subplots()
        sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                    xticklabels=["OK","Stock‑Out"], yticklabels=["OK","Stock‑Out"], ax=ax2)
        ax2.set_xlabel("Predicted"); ax2.set_ylabel("Actual")
        st.pyplot(fig2)


# ─────────────────────────────────────────────────────────────────────────────
# AUTO‑REORDERING PAGE  — drop straight into your dashboard modules file
# ─────────────────────────────────────────────────────────────────────────────
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# If you have a shared render_header() helper, great. Else fallback:
def _render_header(title: str, icon: str = "🛒"):
    st.markdown(f"## {icon} {title}")

# ----------------------------------------------------------------------------
#  Main page loader
# ----------------------------------------------------------------------------
def load_auto_reorder():
    _render_header("Auto Reordering System", "🛒")

    # --- user controls -------------------------------------------------------
    safety_pct = st.slider(
        "Safety‑Stock Buffer (% of Reorder Level)",
        min_value=0, max_value=100, value=20, step=5
    )
    show_expiry_filter = st.checkbox("Exclude medicines expiring within 30 days", value=True)

    # --- file upload ---------------------------------------------------------
    csv = st.file_uploader(
        "📁 Upload CSV with inventory & demand columns",
        type="csv", key="auto_reorder_csv"
    )
    if not csv:
        st.info("Upload a CSV file to generate reorder suggestions.")
        return

    # --- read & validate -----------------------------------------------------
    df = pd.read_csv(csv)
    required = [
        "Medicine Name", "Current_Stock", "Daily_Sales", "Lead_Time_Days",
        "Reorder_Level", "Category", "Region", "Outbreak Indicator", "Expiry Date"
    ]
    missing = [c for c in required if c not in df.columns]
    if missing:
        st.error("Missing columns: " + ", ".join(missing))
        return

    # --- preprocess ----------------------------------------------------------
    df["Expiry Date"] = pd.to_datetime(df["Expiry Date"], errors="coerce")
    today            = pd.Timestamp.today().normalize()
    df["Days_To_Expiry"] = (df["Expiry Date"] - today).dt.days

    if show_expiry_filter:
        df = df[df["Days_To_Expiry"] > 30]

    # Safety stock & trigger
    df["Safety_Stock"] = (df["Reorder_Level"] * safety_pct / 100.0).round().astype(int)

    # Trigger level: RL + Safety
    df["Reorder_Trigger_Level"] = df["Reorder_Level"] + df["Safety_Stock"]

    df["Reorder_Needed"] = df["Current_Stock"] < df["Reorder_Trigger_Level"]

    df["Suggested_Order_Qty"] = (
        df["Reorder_Trigger_Level"] - df["Current_Stock"]
    ).clip(lower=0)

    # --- results -------------------------------------------------------------
    reorder_df = df[df["Reorder_Needed"]].copy()
    st.success(f"💡 {len(reorder_df)} medicines require reordering.")
    st.dataframe(
        reorder_df[[
            "Medicine Name", "Current_Stock", "Reorder_Level",
            "Safety_Stock", "Reorder_Trigger_Level", "Suggested_Order_Qty",
            "Days_To_Expiry", "Region"
        ]]
    )

    # --- download button -----------------------------------------------------
    if not reorder_df.empty:
        st.download_button(
            label="⬇️ Download Reorder List (CSV)",
            data=reorder_df.to_csv(index=False).encode(),
            file_name="auto_reorder_list.csv",
            mime="text/csv"
        )

    # --- optional plot -------------------------------------------------------
    if st.checkbox("📊 Show Current Stock vs Trigger Level Plot"):
        if len(reorder_df) > 30:
            st.info("Plot limited to first 30 medicines for readability.")
        plot_df = reorder_df.head(30)

        fig, ax = plt.subplots(figsize=(10, 5))
        ax.bar(plot_df["Medicine Name"], plot_df["Current_Stock"], label="Current Stock")
        ax.bar(plot_df["Medicine Name"], plot_df["Reorder_Trigger_Level"],
               alpha=0.4, label="Trigger Level")
        ax.set_xticklabels(plot_df["Medicine Name"], rotation=45, ha="right")
        ax.set_ylabel("Units")
        ax.legend()
        ax.set_title("Current Stock vs Trigger Level (top 30)")
        st.pyplot(fig)

def load_multi_location():
    render_header("Multi-Location Inventory Optimization", icon="📍")

    st.subheader("Upload Multi-Location Inventory Data")
    file = st.file_uploader(
        "Upload CSV with Inventory Levels by Location", type="csv", key="multi_loc_data")

    if file:
        with st.spinner("Analyzing stock distribution across locations..."):
            df = pd.read_csv(file)

            required_cols = ["Medicine Name", "Location", "Current Stock", "Min Stock", "Max Stock"]
            if not all(col in df.columns for col in required_cols):
                st.error(f"CSV must contain: {', '.join(required_cols)}")
                return

            # Group by medicine and analyze distribution
            summary = []
            for med in df['Medicine Name'].unique():
                med_df = df[df['Medicine Name'] == med]
                overstocked = med_df[med_df['Current Stock'] > med_df['Max Stock']]
                understocked = med_df[med_df['Current Stock'] < med_df['Min Stock']]

                if not overstocked.empty and not understocked.empty:
                    for _, from_row in overstocked.iterrows():
                        for _, to_row in understocked.iterrows():
                            transfer_qty = min(
                                from_row['Current Stock'] - from_row['Max Stock'],
                                to_row['Min Stock'] - to_row['Current Stock']
                            )
                            if transfer_qty > 0:
                                summary.append({
                                    "Medicine": med,
                                    "From": from_row['Location'],
                                    "To": to_row['Location'],
                                    "Transfer Quantity": int(transfer_qty)
                                })

            if summary:
                st.success(f"Optimized transfer suggestions generated for {len(summary)} cases.")
                result_df = pd.DataFrame(summary)
                st.dataframe(result_df)

                # Optional: download
                csv = result_df.to_csv(index=False).encode()
                st.download_button("📥 Download Transfer Plan", csv, "transfer_plan.csv", "text/csv")
            else:
                st.info("No transfers needed. Stock levels are within optimal range.")
    else:
        st.info("Please upload a CSV file to begin optimization.")

def load_ai_modules():
    render_header("AI Modules", icon="🧠")

    st.markdown("""
    <style>
    .ai-card {
        background-color: #f5f8ff;
        padding: 16px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin-bottom: 16px;
        transition: 0.3s;
    }
    .ai-card:hover {
        background-color: #eef3fc;
    }
    .ai-card h4 {
        margin-top: 0;
        color: #004085;
    }
    .ai-card p {
        color: #1f2937;  /* Darker font for readability */
        margin-bottom: 0;
    }
    </style>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="ai-card">
            <h4>📉 Disease-Aware Forecasting</h4>
            <p>Combines historical demand data with outbreak indicators to optimize stock planning during disease surges.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="ai-card">
            <h4>🧠 Dynamic Demand Clustering</h4>
            <p>Identifies patterns in medicine usage based on geography, season, and demographics to automate reorder adjustments.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="ai-card">
            <h4>🧪 Smart Substitution Engine</h4>
            <p>Uses similarity scores and treatment protocols to recommend alternate medicines during stockouts.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="ai-card">
            <h4>🏆 Supplier Intelligence</h4>
            <p>Ranks vendors by lead time, reliability, defect rate, and pricing using historical order data.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 🔄 More AI modules coming soon...")



def load_billing_analytics():
    render_header("Billing & Sales Analytics", icon="📊")

    st.markdown("""
    <style>
    .metric-card {
        background-color: #f4f6f8;
        padding: 16px;
        border-radius: 12px;
        text-align: center;
        box-shadow: 0 1px 6px rgba(0,0,0,0.1);
    }
    .metric-title {
        color: #1f2937;
        font-size: 16px;
        font-weight: 600;
        margin-bottom: 6px;
    }
    .metric-value {
        color: #2563eb;
        font-size: 22px;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

    # Example placeholder KPIs
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<div class="metric-card"><div class="metric-title">Total Revenue</div><div class="metric-value">₹12,40,000</div></div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="metric-card"><div class="metric-title">Total Bills</div><div class="metric-value">1,210</div></div>', unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="metric-card"><div class="metric-title">Top-Selling Medicine</div><div class="metric-value">Paracetamol</div></div>', unsafe_allow_html=True)

    st.markdown("### 💹 Monthly Revenue Trend")
    import pandas as pd
    import plotly.express as px

    # Simulated data
    data = {
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Revenue": [180000, 220000, 260000, 240000, 300000, 340000],
        "Bills": [180, 200, 210, 230, 260, 330]
    }
    df = pd.DataFrame(data)

    # Revenue Line Chart
    fig = px.line(df, x="Month", y="Revenue", title="Monthly Revenue", markers=True,
                  color_discrete_sequence=["#3b82f6"])
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("### 📈 Billing Volume")
    fig2 = px.bar(df, x="Month", y="Bills", title="Bills Generated per Month",
                  color_discrete_sequence=["#10b981"])
    st.plotly_chart(fig2, use_container_width=True)

    st.markdown("🚧 More analytics like payment mode breakdown, GST reports, and refund tracking will be added soon.")
    
def disease_aware_demand_adjustment():
    render_header("Disease-Aware Forecasting", icon="📉")

    st.subheader("Upload Demand & Outbreak Data")
    file = st.file_uploader("Upload CSV with 'Medicine Name', 'Historical Demand', and 'Outbreak Indicator'", type="csv", key="disease_aware_data")

    if file:
        df = pd.read_csv(file)

        # Basic column validation
        required_cols = ['Medicine Name', 'Historical Demand', 'Outbreak Indicator']
        if not all(col in df.columns for col in required_cols):
            st.error("CSV must contain 'Medicine Name', 'Historical Demand', and 'Outbreak Indicator' columns.")
            return

        # Normalize outbreak indicator
        df['Outbreak Indicator'] = df['Outbreak Indicator'].astype(float)
        df['Historical Demand'] = df['Historical Demand'].astype(float)

        # Adjustable weight for outbreak impact
        outbreak_weight = st.slider("Outbreak Influence Factor", min_value=0.0, max_value=3.0, value=1.5, step=0.1)

        # Calculate adjusted demand
        df['Adjusted Demand'] = df['Historical Demand'] * (1 + outbreak_weight * df['Outbreak Indicator'])

        st.success("Demand adjusted using outbreak awareness.")

        # Show styled table
        st.dataframe(df[['Medicine Name', 'Historical Demand', 'Outbreak Indicator', 'Adjusted Demand']])

        # Optional visualization
        if st.checkbox("📊 Show Demand Comparison Chart"):
            st.bar_chart(df.set_index("Medicine Name")[['Historical Demand', 'Adjusted Demand']])
    else:
        st.info("Upload CSV file to adjust demand forecasts with disease-aware modeling.")
    

    
    
    





if selected == "🏠 Home":
    load_dashboard()                    # or whatever your Home function is called
elif selected == "📈 Demand Forecasting":
    load_forecasting()
elif selected == "⚠️ Stockout Alerts":
    load_stockout_alert()
elif selected == "⏳ Expiry Alerts":
    load_expiry_alert()
elif selected == "🛒 Auto Reordering":
    load_auto_reorder()
elif selected == "📍 Multi-Location Optimization":
    load_multi_location()
elif selected == "📊 Smart Analytics":
    load_ai_modules()                   # adjust to your analytics function
elif selected == "🏥 ERP Integration":
    load_billing_analytics()            # or whatever you’ve named that page
elif selected == "🦠 Disease-Aware Demand Adjustment":
    disease_aware_demand_adjustment()
    
    
# next part 4 of the code

# =================== CONTINUED CODE ===================

