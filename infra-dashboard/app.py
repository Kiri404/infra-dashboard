import streamlit as st
import psutil
from database import init_db, save_metric, load_metrics
from sensors import get_hardware_sensors

# Configuração da página do Streamlit
st.set_page_config(
    page_title="Infra Dashboard | System Monitor",
    page_icon="📊",
    layout="wide",
)

# Inicializa e garante colunas atualizadas no SQLite
init_db()

# Título do Dashboard Bilíngue
st.title("🖥️ Infraestrutura & System Monitoring Dashboard")
st.markdown(
    "Painel interativo em tempo real / *Real-time interactive dashboard for hardware monitoring, "
    "integrated with Python, Streamlit, and SQLite.*"
)

# Botão de atualização manual
if st.button("🔄 Atualizar Métricas / Refresh Metrics"):
    st.rerun()

# Coleta de dados atuais da máquina
cpu_usage = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory()
ram_usage = memory.percent
sensors = get_hardware_sensors()

cpu_temp = sensors["cpu_temp"]
gpu_name = sensors["gpu_name"]
gpu_usage = sensors["gpu_usage"]
gpu_temp = sensors["gpu_temp"]

# Salva no banco de dados
save_metric(
    cpu_percent=cpu_usage,
    ram_percent=ram_usage,
    cpu_temp=cpu_temp,
    gpu_usage=gpu_usage,
    gpu_temp=gpu_temp,
)

# Linha 1 de KPIs: CPU, RAM e Disco Principal
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Uso de CPU / CPU Usage",
        value=f"{cpu_usage}%",
        delta=f"{cpu_usage - 50:.1f}% vs avg" if cpu_usage > 50 else "Estável / Stable",
    )

with col2:
    st.metric(
        label="Memória RAM / RAM Usage",
        value=f"{ram_usage}%",
        delta=f"{round(memory.used / (1024**3), 2)} GB / {round(memory.total / (1024**3), 2)} GB",
    )

with col3:
    disk = psutil.disk_usage("/")
    st.metric(
        label="Disco Principal / Main Disk",
        value=f"{disk.percent}%",
        delta=f"Livre / Free: {round(disk.free / (1024**3), 2)} GB",
    )

# Seção opcional: só aparece se houver dados reais de temperatura ou GPU
has_cpu_temp = cpu_temp is not None
has_gpu_data = gpu_usage is not None or gpu_temp is not None

if has_cpu_temp or has_gpu_data:
    st.markdown("---")
    st.subheader("🌡️ Temperatura & Placa de Vídeo / Thermals & GPU")

    active_cards = []
    if has_cpu_temp:
        active_cards.append(("Temperatura CPU / CPU Temp", f"{cpu_temp} °C"))
    if gpu_usage is not None:
        gpu_label = f"Uso GPU ({gpu_name})" if gpu_name else "Uso GPU / GPU Usage"
        active_cards.append((gpu_label, f"{gpu_usage}%"))
    if gpu_temp is not None:
        active_cards.append(("Temperatura GPU / GPU Temp", f"{gpu_temp} °C"))

    cols_sensors = st.columns(len(active_cards))
    for col, (label, value) in zip(cols_sensors, active_cards):
        with col:
            st.metric(label=label, value=value)

st.markdown("---")

# Seção de Armazenamento (Múltiplos Discos / SSDs)
st.subheader("💾 Unidades de Armazenamento / Storage Drives")
partitions = psutil.disk_partitions(all=False)
cols = st.columns(len(partitions) if len(partitions) > 0 else 1)

for i, partition in enumerate(partitions):
    try:
        p_usage = psutil.disk_usage(partition.mountpoint)
        with cols[i % len(cols)]:
            st.info(f"**Unidade / Drive:** `{partition.device}` ({partition.fstype})")
            st.write(f"Capacidade Total / Total Capacity: **{round(p_usage.total / (1024**3), 2)} GB**")
            st.progress(int(p_usage.percent))
            st.caption(f"Usado / Used: {p_usage.percent}% | Livre / Free: {round(p_usage.free / (1024**3), 2)} GB")
    except PermissionError:
        continue

st.markdown("---")

# Seção de Histórico com Gráficos
st.subheader("📈 Histórico de Coletas / Metrics History (SQLite Database)")
metrics_df = load_metrics(limit=20)

if not metrics_df.empty:
    # Ordena do mais antigo para o mais novo para o gráfico fazer sentido da esquerda para a direita
    metrics_df = metrics_df.iloc[::-1].reset_index(drop=True)

    usage_cols = [
        c for c in ["timestamp", "cpu_percent", "ram_percent", "gpu_usage"]
        if c in metrics_df.columns and metrics_df[c].notna().any()
    ]
    if len(usage_cols) > 1:
        st.caption("Uso (%) / Usage (%)")
        st.line_chart(metrics_df[usage_cols].set_index("timestamp"))

    temp_cols = [
        c for c in ["timestamp", "cpu_temp", "gpu_temp"]
        if c in metrics_df.columns and metrics_df[c].notna().any()
    ]
    if len(temp_cols) > 1:
        st.caption("Temperatura (°C) / Temperature (°C)")
        st.line_chart(metrics_df[temp_cols].set_index("timestamp"))

    with st.expander("Ver dados brutos / View raw database records"):
        st.dataframe(metrics_df, use_container_width=True)
else:
    st.info("Ainda não há dados suficientes gravados no histórico. / Not enough historical data yet.")