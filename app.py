from datetime import datetime, timedelta
import json
import os
import streamlit as st

DATA_FILE = "period_data.json"


def load_data():
  if os.path.exists(DATA_FILE):
    with open(DATA_FILE, "r", encoding="utf-8") as f:
      return json.load(f)
  return {}


def save_data(data):
  with open(DATA_FILE, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=4)


def calculate_cycle_stats(dates_list):
  if not dates_list:
    return None, None, None, 32, []

  sorted_dates = sorted([datetime.strptime(d, "%Y-%m-%d") for d in dates_list])
  last_date = sorted_dates[-1]

  if len(sorted_dates) >= 2:
    differences = [
        (sorted_dates[i] - sorted_dates[i - 1]).days
        for i in range(1, len(sorted_dates))
    ]
    avg_cycle = round(sum(differences) / len(differences))
  else:
    avg_cycle = 32

  next_period = last_date + timedelta(days=avg_cycle)
  peak_libido = next_period - timedelta(days=14)

  # Formato corto DD/MM/AAAA para mejor visualización
  return (
      last_date.strftime("%d/%m/%Y"),
      next_period.strftime("%d/%m/%Y"),
      peak_libido.strftime("%d/%m/%Y"),
      avg_cycle,
      [d.strftime("%Y-%m-%d") for d in sorted_dates],
  )


st.set_page_config(
    page_title="Registro y Estimación de Ciclos", page_icon="🩸", layout="centered"
)

# Ajuste de tamaño de letra en las tarjetas para evitar cortes
st.markdown(
    """
    <style>
    [data-testid="stMetricValue"] {
        font-size: 1.6rem !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🩸 Gestor y Estimador de Ciclos")
st.markdown(
    "Lleva el registro de múltiples perfiles, calcula próximas fechas y estima"
    " ventanas de mayor actividad hormonal."
)

data = load_data()

# --- Barra lateral para gestión de perfiles ---
st.sidebar.header("👥 Perfiles")
profile_names = list(data.keys())

selected_profile = st.sidebar.selectbox(
    "Seleccionar Perfil", ["-- Seleccionar --"] + profile_names
)

new_profile_name = st.sidebar.text_input("Añadir nuevo perfil (Nombre/Alias)")
if st.sidebar.button("Crear Perfil"):
  clean_name = new_profile_name.strip()
  if clean_name:
    if clean_name in data:
      st.sidebar.error("Este perfil ya existe.")
    else:
      data[clean_name] = {"dates": []}
      save_data(data)
      st.sidebar.success(f"Perfil '{clean_name}' creado con éxito.")
      st.rerun()
  else:
    st.sidebar.warning("Ingresa un nombre válido.")

# --- Vista Principal del Perfil Seleccionado ---
if selected_profile != "-- Seleccionar --":
  st.divider()
  st.subheader(f"Perfil activo: 👤 {selected_profile}")

  col1, col2 = st.columns([2, 1])
  with col1:
    new_period_date = st.date_input(
        "Fecha de inicio del periodo", value=datetime.today()
    )
  with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Registrar Fecha"):
      date_str = new_period_date.strftime("%Y-%m-%d")
      if date_str not in data[selected_profile]["dates"]:
        data[selected_profile]["dates"].append(date_str)
        save_data(data)
        st.success(f"Fecha {date_str} registrada correctamente.")
        st.rerun()
      else:
        st.warning("Esta fecha ya está registrada para este perfil.")

  profile_dates = data[selected_profile]["dates"]
  if profile_dates:
    last_p, next_p, peak_l, avg_c, sorted_d = calculate_cycle_stats(
        profile_dates
    )

    st.markdown("### 📊 Estimaciones Actuales")
    # Fila 1: Último periodo y duración
    row1_col1, row1_col2 = st.columns(2)
    row1_col1.metric("Último Periodo", last_p)
    row1_col2.metric("Duración Promedio", f"{avg_c} días")

    # Fila 2: Próxima menstruación y pico de líbido
    row2_col1, row2_col2 = st.columns(2)
    row2_col1.metric("Próxima Menstruación", next_p)
    row2_col2.metric("Pico de Líbido / Ovulación", peak_l)

    st.markdown("### 📅 Historial de Fechas Registradas")
    for d in reversed(sorted_d):
      formatted_hist = datetime.strptime(d, "%Y-%m-%d").strftime("%d/%m/%Y")
      col_date, col_del = st.columns([4, 1])
      col_date.text(f"• {formatted_hist}")
      if col_del.button("Eliminar", key=f"del_{selected_profile}_{d}"):
        data[selected_profile]["dates"].remove(d)
        save_data(data)
        st.rerun()
  else:
    st.info(
        "Aún no hay fechas registradas para este perfil. Agrega la primera fecha"
        " arriba."
    )
else:
  st.info(
      "👈 Selecciona un perfil existente en la barra lateral o crea uno nuevo"
      " para comenzar."
  )
