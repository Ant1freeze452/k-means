// Вычисляет квадрат евклидова расстояния между двумя точками
double dist_sq(Point a, Point b);

// Обновляет координаты центров кластеров на основе средних значений точек в каждом кластере
// ИСПРАВЛЕНИЕ: имя было update_centers — приведено в соответствие с реализацией в kmeans.c
void update(Point* data, int n, int k, int* labels, Point* cent);

// Основная реализация алгоритма k-means
// Возвращает количество итераций до нахождения оптимального центра без дальнейшего сдвига точек
int kmeans(Point* data, int n, int k, int* labels, Point* centers);

// Вычисляет сумму квадратов расстояний от точки до центроида её кластера
// Чем ниже значение WCSS, тем ближе точки к центроидам, что указывает на хорошо определённые и плотно упакованные кластеры
double wcss(Point* data, int n, int* labels, Point* centers);

// Вычисляет расстояние от заданной точки до прямой через две другие точки
// Используется для определения "локтя" на графике
double dist_line(int x0, double y0, int x1, double y1, int x2, double y2);

// Строит горизонтальный ASCII-график значений WCSS по разным значениям k
void graf_wcss(double* wcss);

// Генерирует случайные точки с явной кластерной структурой вокруг num_clusters центров в диапазоне [0, range)
// ИЗМЕНЕНИЕ: добавлен параметр num_clusters для создания датасета с заранее известной кластерной структурой
void generate_rndm(Point* data, int n, int range, int num_clusters);

// Читает точки с ввода и проверяет правильность введённого формата
void input(Point* data, int n);

// Выводит координаты точек, сгруппированных по их кластерам
void clusters(Point* data, int n, int* labels, int k);

// Выводит координаты центров кластеров
void print_centers(Point* cent, int k);

// Сохраняет точки и центроиды в CSV-файл для последующей визуализации на Python
void csv(Point* data, int n, int* labels, Point* cent, int k, const char* filename);