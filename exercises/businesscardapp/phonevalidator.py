from PyQt6.QtGui import QValidator


from PyQt6.QtGui import QValidator


class PhoneValidator(QValidator):
    def validate(self, text, position):
        # Block non-numeric characters.
        if any(char not in "0123456789" for char in text):
            state = QValidator.State.Invalid

        # Only exactly 10 digits is complete.
        elif len(text) == 10:
            state = QValidator.State.Acceptable

        # Allow editing shorter or longer numbers.
        else:
            state = QValidator.State.Intermediate

        return state, text, position