"""This module visualizes k-means clusters from CSV and evaluates clustering quality"""
import pandas as pd          # Библиотека для работы с таблицами
import matplotlib.pyplot as plt  # Библиотека для построения графиков

# Загружаем данные из CSV-файла, который был сгенерирован С
df = pd.read_csv("clusters.csv")

points  = df[df['type'] == 'point'].copy()
centers = df[df['type'] == 'center'].copy()

# Создаем фигуру и ось для построения графика
fig, ax = plt.subplots()

# Отображаем все точки по кластерам
for cluster_id in sorted(points['cluster'].unique()):

    # Фильтруем только точки (не центроиды), принадлежащие текущему кластеру
    group = points[points['cluster'] == cluster_id]
    ax.scatter(group['x'], group['y'], label=f"Cluster {cluster_id + 1}", s=15)  # Рисуем точки кластера

# Выделяем центроиды кластера красным цветом
ax.scatter(centers['x'], centers['y'], color='red', s=100, marker='X', label="Centroids", zorder=5)

# ── Метрики качества кластеризации (опционально, задача 5) ────────────────────

# Инерция (WCSS) — сумма квадратов расстояний точек до их центроидов
# Та же метрика, что вычисляется в С-программе; здесь выводится для наглядности
inertia = sum(
    (row['x'] - centers.loc[centers['cluster'] == row['cluster'], 'x'].values[0]) ** 2 +
    (row['y'] - centers.loc[centers['cluster'] == row['cluster'], 'y'].values[0]) ** 2
    for _, row in points.iterrows()
)
print(f"Inertia (WCSS) = {inertia:.2f}  (ниже → точки плотнее к центроидам)")

# Силуэтный коэффициент — оценивает чёткость разделения кластеров.
# Значение близкое к 1 — кластеры чёткие; близкое к 0 — кластеры перекрываются.
# Требует scikit-learn: pip install scikit-learn
k = len(centers)
silhouette_info = ""
if k >= 2:
    try:
        from sklearn.metrics import silhouette_score
        score = silhouette_score(points[['x', 'y']], points['cluster'])
        print(f"Silhouette Score  = {score:.4f}  (ближе к 1 → кластеры чётче)")
        silhouette_info = f"\nSilhouette Score = {score:.3f}"
    except ImportError:
        print("sklearn не установлен — силуэтный коэффициент недоступен.")
        print("Установите: pip install scikit-learn")
else:
    print("Силуэтный коэффициент не вычисляется при k = 1.")

# Оформление графика
plt.title(f"k = {k}{silhouette_info}")  # Заголовок с количеством кластеров

# Форматирование таблицы с обозначением кластеров и центроидов
plt.legend(                                    
    loc='upper left',
    fontsize='small',
    title_fontsize='medium'
)
plt.grid(True)       # Включаем сетку
plt.axis("equal")    # Равномерные масштабы по осям X и Y
plt.tight_layout()
plt.show()           # Показываем график

# Примечание: для запуска нужно установить библиотеки:
# pip install pandas matplotlib scikit-learn