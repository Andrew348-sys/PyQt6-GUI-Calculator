import sys
import ast
from PyQt6 import QtWidgets, uic


def safe_eval(expr: str):
    """Safely evaluate a basic arithmetic expression."""
    def _eval(node):
        if isinstance(node, ast.BinOp):
            left = _eval(node.left)
            right = _eval(node.right)
            op = node.op
            if isinstance(op, ast.Add):
                return left + right
            if isinstance(op, ast.Sub):
                return left - right
            if isinstance(op, ast.Mult):
                return left * right
            if isinstance(op, ast.Div):
                return left / right
            raise ValueError("Unsupported operator")
        elif isinstance(node, ast.UnaryOp):
            operand = _eval(node.operand)
            if isinstance(node.op, ast.UAdd):
                return +operand
            if isinstance(node.op, ast.USub):
                return -operand
            raise ValueError("Unsupported unary op")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError("Unsupported constant")
        elif isinstance(node, ast.Expr):
            return _eval(node.value)
        else:
            raise ValueError("Unsupported expression")

    parsed = ast.parse(expr, mode="eval")
    return _eval(parsed.body)


class Calculator(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi("calculator.ui", self)  # Change if filename is different

        # Connect number buttons
        for i in range(1,10):
            getattr(self, f"pushButton_{i}").clicked.connect(lambda _, x=str(i): self.add_to_display(x))

        self.pushButton_doublezero.clicked.connect(lambda:self.add_to_display('00'))
        self.pushButton_zero.clicked.connect(lambda:self.add_to_display('0'))
        self.point.clicked.connect(lambda:self.add_to_display('.'))
        self.Percentbtn.clicked.connect(lambda:self.add_to_display('%'))

        # Connect operators
        self.addbtn.clicked.connect(lambda: self.add_to_display("+"))
        self.minusbtn.clicked.connect(lambda: self.add_to_display("-"))
        self.multiplybtn.clicked.connect(lambda: self.add_to_display("*"))
        self.Dividebtn.clicked.connect(lambda: self.add_to_display("/"))

        # Special buttons
        self.ClearBtn.clicked.connect(self.clear_display)
        self.Backspace.clicked.connect(self.backspace)
        self.equalbtn.clicked.connect(self.calculate_result)

    def add_to_display(self, value):
        self.Display.setText(self.Display.text() + value)

    def clear_display(self):
        self.Display.clear()

    def backspace(self):
        current = self.Display.text()
        self.Display.setText(current[:-1])

    def calculate_result(self):
        
        try:
            expr = self.Display.text()
            if "%" in expr:
                expr = expr.replace("%", "/100")

            result = safe_eval(expr)
            self.Display.setText(str(result))
        except Exception:
            self.Display.setText("Error")
            self.Display.setStyleSheet("color: red;")



if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())
