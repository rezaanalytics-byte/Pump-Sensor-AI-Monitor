import sys
import os
import joblib
import numpy as np
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QGroupBox, QFormLayout, QMessageBox, QTextEdit)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QColor

MODEL_PATH = os.path.join('models', 'pump_model.joblib')

class PumpMonitorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        if not os.path.exists(MODEL_PATH):
            QMessageBox.critical(self, "خطا", "مدل پیدا نشد! لطفاً ابتدا train.py را اجرا کنید.")
            sys.exit()
            
        self.model = joblib.load(MODEL_PATH)
        self.sensors = ['sensor_04', 'sensor_10', 'sensor_11']
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('سیستم هوشمند پایش پمپ - نسخه اپراتور')
        self.setGeometry(100, 100, 700, 800)
        self.setStyleSheet("QMainWindow { background-color: #f0f4f8; }")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(15)

        # ===== عنوان =====
        title = QLabel("🔧 سیستم هوشمند پایش پمپ")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Tahoma", 18, QFont.Bold))
        title.setStyleSheet("color: #1a5276; margin: 10px 0;")
        main_layout.addWidget(title)

        subtitle = QLabel("مقادیر سه سنسور اصلی را وارد کنید تا وضعیت پمپ بررسی شود")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setFont(QFont("Tahoma", 11))
        subtitle.setStyleSheet("color: #566573; margin-bottom: 10px;")
        main_layout.addWidget(subtitle)

        # ===== ورودی سنسورها =====
        input_group = QGroupBox("📊 مقادیر سنسورها")
        input_group.setFont(QFont("Tahoma", 11, QFont.Bold))
        input_layout = QFormLayout()
        self.inputs = []
        
        sensor_labels = {
            'sensor_04': 'سنسور اصلی (مهم‌ترین)',
            'sensor_10': 'سنسور دوم',
            'sensor_11': 'سنسور سوم'
        }
        
        for sensor in self.sensors:
            inp = QLineEdit()
            inp.setPlaceholderText(f"عدد {sensor_labels[sensor]} را اینجا بنویسید")
            inp.setFont(QFont("Tahoma", 12))
            inp.setStyleSheet("""
                QLineEdit {
                    padding: 10px;
                    border: 2px solid #aed6f1;
                    border-radius: 6px;
                    background-color: white;
                }
                QLineEdit:focus {
                    border-color: #2e86c1;
                }
            """)
            input_layout.addRow(f"{sensor}:", inp)
            self.inputs.append(inp)
        
        input_group.setLayout(input_layout)
        main_layout.addWidget(input_group)

        # ===== دکمه‌ها =====
        btn_layout = QHBoxLayout()
        
        self.analyze_btn = QPushButton("🔍 بررسی وضعیت پمپ")
        self.analyze_btn.setFont(QFont("Tahoma", 12, QFont.Bold))
        self.analyze_btn.setStyleSheet("""
            QPushButton {
                background-color: #2e86c1;
                color: white;
                padding: 15px;
                border-radius: 8px;
                border: none;
            }
            QPushButton:hover { background-color: #1b4f72; }
            QPushButton:pressed { background-color: #154360; }
        """)
        self.analyze_btn.clicked.connect(self.analyze)
        btn_layout.addWidget(self.analyze_btn)

        self.optimize_btn = QPushButton("💡 پیشنهاد بهبود")
        self.optimize_btn.setFont(QFont("Tahoma", 12, QFont.Bold))
        self.optimize_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                padding: 15px;
                border-radius: 8px;
                border: none;
            }
            QPushButton:hover { background-color: #1e8449; }
            QPushButton:pressed { background-color: #196f3d; }
        """)
        self.optimize_btn.clicked.connect(self.optimize)
        btn_layout.addWidget(self.optimize_btn)
        
        main_layout.addLayout(btn_layout)

        # ===== کادر نتیجه وضعیت =====
        status_group = QGroupBox("📋 نتیجه بررسی")
        status_group.setFont(QFont("Tahoma", 11, QFont.Bold))
        status_layout = QVBoxLayout()
        
        self.result_label = QLabel("⏳ هنوز بررسی انجام نشده است. لطفاً مقادیر را وارد کنید و دکمه را بزنید.")
        self.result_label.setAlignment(Qt.AlignCenter)
        self.result_label.setFont(QFont("Tahoma", 13))
        self.result_label.setStyleSheet("""
            background-color: white;
            padding: 20px;
            border-radius: 8px;
            border: 2px solid #d5dbdb;
            min-height: 80px;
        """)
        status_layout.addWidget(self.result_label)
        status_group.setLayout(status_layout)
        main_layout.addWidget(status_group)

        # ===== کادر پیشنهادات =====
        suggest_group = QGroupBox("🎯 راهنمای بهبود وضعیت")
        suggest_group.setFont(QFont("Tahoma", 11, QFont.Bold))
        suggest_layout = QVBoxLayout()
        
        self.suggestion_box = QTextEdit()
        self.suggestion_box.setReadOnly(True)
        self.suggestion_box.setFont(QFont("Tahoma", 12))
        self.suggestion_box.setStyleSheet("""
            QTextEdit {
                background-color: #fef9e7;
                border: 2px solid #f39c12;
                border-radius: 8px;
                padding: 15px;
                min-height: 250px;
            }
        """)
        self.suggestion_box.setPlaceholderText("بعد از زدن دکمه 'پیشنهاد بهبود'، راهنمایی‌های لازم اینجا نمایش داده می‌شود...")
        suggest_layout.addWidget(self.suggestion_box)
        suggest_group.setLayout(suggest_layout)
        main_layout.addWidget(suggest_group)

    def analyze(self):
        """بررسی وضعیت پمپ"""
        try:
            values = [float(inp.text()) for inp in self.inputs]
            prediction = self.model.predict([values])[0]
            proba = self.model.predict_proba([values])[0][1] * 100

            if prediction == 1:
                # وضعیت خراب
                if proba > 80:
                    severity = "🔴 بسیار خطرناک"
                elif proba > 50:
                    severity = "🟠 خطرناک"
                else:
                    severity = "🟡 نیاز به بررسی"
                
                self.result_label.setText(
                    f"{severity}\n\n"
                    f"⚠️ پمپ در وضعیت غیرعادی است!\n"
                    f"احتمال خرابی: {proba:.1f}%\n\n"
                    f"👉 لطفاً دکمه 'پیشنهاد بهبود' را بزنید تا راهنمایی شوید."
                )
                self.result_label.setStyleSheet("""
                    background-color: #fadbd8;
                    color: #922b21;
                    padding: 20px;
                    border-radius: 8px;
                    border: 3px solid #e74c3c;
                    min-height: 80px;
                    font-weight: bold;
                """)
            else:
                # وضعیت سالم
                self.result_label.setText(
                    f"🟢 عالی!\n\n"
                    f"✅ پمپ در وضعیت کاملاً سالم است.\n"
                    f"احتمال خرابی: {proba:.1f}%\n\n"
                    f"👍 نیازی به هیچ اقدامی نیست. به کار عادی ادامه دهید."
                )
                self.result_label.setStyleSheet("""
                    background-color: #d5f5e3;
                    color: #1e8449;
                    padding: 20px;
                    border-radius: 8px;
                    border: 3px solid #27ae60;
                    min-height: 80px;
                    font-weight: bold;
                """)
        except ValueError:
            QMessageBox.warning(self, "خطا در ورودی", 
                "لطفاً در هر سه کادر، فقط عدد وارد کنید.\nمثال: 627.31")

    def optimize(self):
        """پیشنهاد بهبود به زبان ساده"""
        try:
            values = [float(inp.text()) for inp in self.inputs]
            current_proba = self.model.predict_proba([values])[0][1] * 100
            
            # اگر وضعیت سالم است، اصلاً پیشنهاد نده
            if current_proba < 5.0:
                self.suggestion_box.setPlainText(
                    "🟢 وضعیت پمپ عالی است!\n\n"
                    "✅ هیچ کاری لازم نیست انجام دهید.\n"
                    "پمپ شما در بهترین حالت خود کار می‌کند.\n\n"
                    "💡 نکته: فقط مقادیر سنسورها را به همین شکل نگه دارید."
                )
                return
            
            suggestions = []
            
            # برای هر سنسور، تغییرات مختلف را تست کن
            for i, sensor_name in enumerate(self.sensors):
                current_value = values[i]
                best_adjustment = None
                best_score = current_proba
                
                # تست تغییرات از -50% تا +50%
                for percentage in np.arange(-0.5, 0.51, 0.05):
                    test_values = values.copy()
                    test_values[i] = current_value * (1 + percentage)
                    test_values[i] = max(0, test_values[i])
                    
                    test_proba = self.model.predict_proba([test_values])[0][1] * 100
                    
                    # فقط بهبودهای معنادار (بیش از 2%)
                    if test_proba < best_score - 2.0:
                        best_score = test_proba
                        best_adjustment = percentage
                
                if best_adjustment is not None:
                    new_value = current_value * (1 + best_adjustment)
                    improvement = current_proba - best_score
                    suggestions.append({
                        'sensor': sensor_name,
                        'current': current_value,
                        'suggested': new_value,
                        'change': best_adjustment * 100,
                        'improvement': improvement
                    })
            
            # مرتب‌سازی بر اساس بیشترین بهبود
            suggestions.sort(key=lambda x: x['improvement'], reverse=True)
            
            # ساخت متن راهنما به زبان ساده
            text = ""
            
            if not suggestions:
                text = (
                    "⚠️ وضعیت پمپ نیاز به بررسی دارد،\n"
                    "اما تغییر ساده‌ای در سنسورها پیشنهاد نمی‌شود.\n\n"
                    "👉 توصیه: با تیم فنی تماس بگیرید."
                )
            else:
                text = f"📊 وضعیت فعلی: احتمال خرابی {current_proba:.1f}%\n\n"
                text += "━━━━━━━━━━━━━━━━━━━━━━━\n\n"
                text += "🎯 برای بهبود وضعیت پمپ، این کارها را به ترتیب انجام دهید:\n\n"
                
                for i, sugg in enumerate(suggestions[:3], 1):
                    direction = "کاهش دهید" if sugg['change'] < 0 else "افزایش دهید"
                    amount = abs(sugg['change'])
                    
                    text += f"🔹 اقدام {i} (اولویت بالا):\n"
                    text += f"   مقدار پارامتر مربوط به سنسور {sugg['sensor']} را حدود {amount:.0f}% {direction}.\n"
                    text += f"   📌 عدد فعلی روی نمایشگر: {sugg['current']:.1f}\n"
                    text += f"   🎯 عدد هدف: {sugg['suggested']:.1f}\n"
                    text += f"   ✅ تأثیر: احتمال خرابی حدود {sugg['improvement']:.1f}% کمتر می‌شود.\n\n"
                
                text += "━━━━━━━━━━━━━━━━━━━━━━━\n\n"
                text += "💡 نکته مهم:\n"
                text += "این پیشنهادات بر اساس تحلیل داده‌های گذشته است.\n"
                text += "قبل از اعمال تغییرات بزرگ، حتماً با مسئول فنی مشورت کنید."
            
            self.suggestion_box.setPlainText(text)
            
        except ValueError:
            QMessageBox.warning(self, "خطا در ورودی", 
                "لطفاً در هر سه کادر، فقط عدد وارد کنید.")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    window = PumpMonitorApp()
    window.show()
    sys.exit(app.exec_())