#!/usr/bin/env python3
# font_editor.py - Редактор шрифтов 8x12 для STEX OS

import sys
import json
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QListWidget, QGridLayout, QLabel, QFileDialog,
    QMessageBox, QSpinBox, QGroupBox
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPainter, QColor, QPen, QBrush


# Порядок символов (должен совпадать с LITERS в вашем коде)
LITERS = [
    '�', ' ', '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/',
    '0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
    ':', ';', '<', '=', '>', '?', '@',
    'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M',
    'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
    '[', '\\', ']', '^', '_', '`',
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
    'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
    '{', '|', '}', '~',
    'А', 'Б', 'В', 'Г', 'Д', 'Е', 'Ж', 'З', 'И', 'Й', 'К', 'Л', 'М',
    'Н', 'О', 'П', 'Р', 'С', 'Т', 'У', 'Ф', 'Х', 'Ц', 'Ч', 'Ш', 'Щ', 'Ъ', 'Ы', 'Ь', 'Э', 'Ю', 'Я',
    'а', 'б', 'в', 'г', 'д', 'е', 'ж', 'з', 'и', 'й', 'к', 'л', 'м',
    'н', 'о', 'п', 'р', 'с', 'т', 'у', 'ф', 'х', 'ц', 'ч', 'ш', 'щ', 'ъ', 'ы', 'ь', 'э', 'ю', 'я'
]


class FontGrid(QWidget):
    """Сетка для редактирования одного символа (8x12 пикселей)"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.cell_size = 24
        self.cols = 8
        self.rows = 12
        self.pixels = [[0] * self.cols for _ in range(self.rows)]
        self.setFixedSize(
            self.cols * self.cell_size + 2,
            self.rows * self.cell_size + 2
        )
        self.setMouseTracking(True)
        self.drawing = False
        
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, False)
        
        # Фон
        painter.fillRect(0, 0, self.width(), self.height(), QColor(40, 40, 40))
        
        # Сетка
        for y in range(self.rows):
            for x in range(self.cols):
                rect_x = x * self.cell_size + 1
                rect_y = y * self.cell_size + 1
                
                if self.pixels[y][x]:
                    painter.fillRect(rect_x, rect_y, 
                                   self.cell_size - 1, self.cell_size - 1,
                                   QColor(200, 200, 200))
                else:
                    painter.fillRect(rect_x, rect_y,
                                   self.cell_size - 1, self.cell_size - 1,
                                   QColor(60, 60, 60))
        
        # Линии сетки
        pen = QPen(QColor(80, 80, 80))
        painter.setPen(pen)
        for y in range(self.rows + 1):
            painter.drawLine(0, y * self.cell_size, 
                           self.cols * self.cell_size, y * self.cell_size)
        for x in range(self.cols + 1):
            painter.drawLine(x * self.cell_size, 0,
                           x * self.cell_size, self.rows * self.cell_size)
    
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drawing = True
            self.toggle_pixel(event.pos().x(), event.pos().y())
        elif event.button() == Qt.RightButton:
            self.drawing = True
            self.erase_pixel(event.pos().x(), event.pos().y())
    
    def mouseReleaseEvent(self, event):
        self.drawing = False
    
    def mouseMoveEvent(self, event):
        if self.drawing:
            if event.buttons() & Qt.LeftButton:
                self.toggle_pixel(event.pos().x(), event.pos().y())
            elif event.buttons() & Qt.RightButton:
                self.erase_pixel(event.pos().x(), event.pos().y())
    
    def toggle_pixel(self, mx, my):
        x = mx // self.cell_size
        y = my // self.cell_size
        if 0 <= x < self.cols and 0 <= y < self.rows:
            self.pixels[y][x] = 1
            self.update()
    
    def erase_pixel(self, mx, my):
        x = mx // self.cell_size
        y = my // self.cell_size
        if 0 <= x < self.cols and 0 <= y < self.rows:
            self.pixels[y][x] = 0
            self.update()
    
    def set_pixels(self, byte_list):
        """Загрузить 12 байт в сетку"""
        for y in range(min(self.rows, len(byte_list))):
            byte = byte_list[y]
            for x in range(self.cols):
                self.pixels[y][x] = 1 if (byte >> (7 - x)) & 1 else 0
        self.update()
    
    def get_bytes(self):
        """Получить 12 байт из сетки"""
        result = []
        for y in range(self.rows):
            byte = 0
            for x in range(self.cols):
                if self.pixels[y][x]:
                    byte |= (1 << (7 - x))
            result.append(byte)
        return result
    
    def clear(self):
        """Очистить сетку"""
        self.pixels = [[0] * self.cols for _ in range(self.rows)]
        self.update()


class FontEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("STEX Font Editor 8x12")
        self.setGeometry(100, 100, 900, 600)
        
        # Шрифт
        self.font_data = {}
        self.current_char_index = 0
        
        # Создаём пустой шрифт
        for char in LITERS:
            self.font_data[char] = [0] * 12
        
        self.init_ui()
        self.update_display()
    
    def init_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QHBoxLayout(central)
        
        # Левая панель - список символов
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(5, 5, 5, 5)
        
        # Поиск символа
        self.char_index_spin = QSpinBox()
        self.char_index_spin.setRange(0, len(LITERS) - 1)
        self.char_index_spin.valueChanged.connect(self.on_spin_changed)
        left_layout.addWidget(QLabel("Индекс символа:"))
        left_layout.addWidget(self.char_index_spin)
        
        self.char_list = QListWidget()
        for i, char in enumerate(LITERS):
            display = f"{i}: {char!r}"
            self.char_list.addItem(display)
        self.char_list.currentRowChanged.connect(self.on_char_selected)
        left_layout.addWidget(QLabel("Список символов:"))
        left_layout.addWidget(self.char_list)
        
        layout.addWidget(left_panel)
        
        # Центральная панель - редактор сетки
        center_panel = QWidget()
        center_layout = QVBoxLayout(center_panel)
        
        self.char_label = QLabel("Символ: ")
        self.char_label.setAlignment(Qt.AlignCenter)
        self.char_label.setStyleSheet("font-size: 24px;")
        center_layout.addWidget(self.char_label)
        
        self.grid = FontGrid()
        center_layout.addWidget(self.grid, alignment=Qt.AlignCenter)
        
        # Кнопки
        btn_layout = QHBoxLayout()
        
        clear_btn = QPushButton("Очистить")
        clear_btn.clicked.connect(self.grid.clear)
        btn_layout.addWidget(clear_btn)
        
        copy_btn = QPushButton("Копировать")
        copy_btn.clicked.connect(self.copy_char)
        btn_layout.addWidget(copy_btn)
        
        paste_btn = QPushButton("Вставить")
        paste_btn.clicked.connect(self.paste_char)
        btn_layout.addWidget(paste_btn)
        
        center_layout.addLayout(btn_layout)
        layout.addWidget(center_panel)
        
        # Правая панель - кнопки сохранения/загрузки
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        
        load_btn = QPushButton("Загрузить .py шрифт")
        load_btn.clicked.connect(self.load_font)
        right_layout.addWidget(load_btn)
        
        save_py_btn = QPushButton("Сохранить как .py")
        save_py_btn.clicked.connect(self.save_font_py)
        right_layout.addWidget(save_py_btn)
        
        save_bin_btn = QPushButton("Сохранить как .bin")
        save_bin_btn.clicked.connect(self.save_font_bin)
        right_layout.addWidget(save_bin_btn)
        
        right_layout.addStretch()
        
        # Предпросмотр байтов
        self.bytes_label = QLabel("Байты: []")
        self.bytes_label.setWordWrap(True)
        self.bytes_label.setStyleSheet("font-family: monospace; font-size: 10px;")
        right_layout.addWidget(self.bytes_label)
        
        layout.addWidget(right_panel)
    
    def on_char_selected(self, index):
        if index >= 0:
            self.current_char_index = index
            self.char_index_spin.setValue(index)
            self.update_display()
    
    def on_spin_changed(self, value):
        if 0 <= value < len(LITERS):
            self.current_char_index = value
            self.char_list.setCurrentRow(value)
            self.update_display()
    
    def update_display(self):
        """Обновить отображение текущего символа"""
        if 0 <= self.current_char_index < len(LITERS):
            char = LITERS[self.current_char_index]
            self.char_label.setText(f"Символ: {char!r} (индекс: {self.current_char_index})")
            
            # Загружаем байты в сетку
            self.grid.set_pixels(self.font_data[char])
            
            # Обновляем предпросмотр байтов
            bytes_list = self.font_data[char]
            hex_str = ', '.join([f'0x{b:02x}' for b in bytes_list])
            self.bytes_label.setText(f"[{hex_str}]")
    
    def copy_char(self):
        """Копировать текущий символ в буфер"""
        char = LITERS[self.current_char_index]
        self._clipboard = self.font_data[char].copy()
        QMessageBox.information(self, "Копировать", f"Символ {char!r} скопирован")
    
    def paste_char(self):
        """Вставить символ из буфера"""
        if hasattr(self, '_clipboard'):
            char = LITERS[self.current_char_index]
            self.font_data[char] = self._clipboard.copy()
            self.update_display()
    
    def load_font(self):
        """Загрузить шрифт из .py файла"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Открыть файл шрифта", "", "Python Files (*.py);;All Files (*)"
        )
        if not file_path:
            return
        
        try:
            # Выполняем файл для получения словаря FONT_8X12
            namespace = {}
            with open(file_path, 'r', encoding='utf-8') as f:
                code = f.read()
            exec(code, namespace)
            
            if 'FONT_8X12' in namespace:
                self.font_data = namespace['FONT_8X12']
                QMessageBox.information(
                    self, "Загружено", 
                    f"Загружено {len(self.font_data)} символов"
                )
            else:
                QMessageBox.warning(self, "Ошибка", "FONT_8X12 не найден в файле")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка загрузки", str(e))
        
        self.update_display()
    
    def save_font_py(self):
        """Сохранить шрифт в .py файл"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Сохранить как Python", "font_8x12.py", "Python Files (*.py)"
        )
        if not file_path:
            return
        
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write("FONT_8X12 = {\n")
                
                # Группы символов с комментариями
                groups = [
                    ("Специальные символы", range(0, 16)),
                    ("Цифры", range(16, 26)),
                    ("Знаки пунктуации", range(26, 33)),
                    ("Заглавные латинские", range(33, 59)),
                    ("Строчные латинские", range(59, 85)),
                    ("Скобки и спецсимволы", range(85, 95)),
                    ("Заглавные русские", range(95, 128)),
                    ("Строчные русские", range(128, 161)),
                ]
                
                for group_name, indices in groups:
                    f.write(f"    # {group_name}\n")
                    for i in indices:
                        if i < len(LITERS):
                            char = LITERS[i]
                            bytes_list = self.font_data.get(char, [0]*12)
                            hex_str = ', '.join([f'0x{b:02x}' for b in bytes_list])
                            
                            # Экранируем специальные символы
                            if char == "'":
                                char_repr = '"\'"'
                            elif char == '\\':
                                char_repr = '"\\\\"'
                            else:
                                char_repr = repr(char)
                            
                            f.write(f"    {char_repr}: [{hex_str}],\n")
                    f.write("\n")
                
                f.write("}\n")
            
            QMessageBox.information(self, "Сохранено", f"Шрифт сохранён в {file_path}")
        except Exception as e:
            QMessageBox.critical(self, "Ошибка сохранения", str(e))
    
    def save_font_bin(self):
        """Сохранить шрифт в бинарный .bin файл"""
        file_path, _ = QFileDialog.getSaveFileName(
            self, "Сохранить как бинарный", "sys.bin", "Binary Files (*.bin)"
        )
        if not file_path:
            return
        
        try:
            # Сохраняем байты для каждого символа в порядке LITERS
            binary_data = bytearray()
            for char in LITERS:
                bytes_list = self.font_data.get(char, [0]*12)
                binary_data.extend(bytes_list[:12])
            
            with open(file_path, 'wb') as f:
                f.write(binary_data)
            
            QMessageBox.information(
                self, "Сохранено", 
                f"Сохранено {len(LITERS)} символов ({len(binary_data)} байт)"
            )
        except Exception as e:
            QMessageBox.critical(self, "Ошибка сохранения", str(e))


def main():
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    # Тёмная тема
    app.setStyleSheet("""
        QWidget {
            background-color: #2b2b2b;
            color: #cccccc;
        }
        QPushButton {
            background-color: #3c3c3c;
            border: 1px solid #555;
            padding: 5px 15px;
            border-radius: 3px;
        }
        QPushButton:hover {
            background-color: #4c4c4c;
        }
        QListWidget {
            background-color: #1e1e1e;
            border: 1px solid #555;
        }
        QSpinBox {
            background-color: #1e1e1e;
            border: 1px solid #555;
            padding: 3px;
        }
    """)
    
    editor = FontEditor()
    editor.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()