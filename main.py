# main.py
from unittest import main
import time_series_visualizer

# Testar as funções
time_series_visualizer.draw_line_plot()
time_series_visualizer.draw_bar_plot()
time_series_visualizer.draw_box_plot()

# Rodar os testes unitários automaticamente
if __name__ == "__main__":
    main(module='test_module', exit=False)