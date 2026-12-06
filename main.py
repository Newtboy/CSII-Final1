from PyQt6.QtWidgets import QApplication, QMessageBox

from lojick import *

def main() -> None: # {
	"""The actual do-er of this project"""
	app = QApplication([])
	reply = QMessageBox.question(
		None,
		"Confirmation",
		"Are you grading this?",
		QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
	)

	if reply == QMessageBox.StandardButton.No:
		grading = False
	# }
	else:
		grading = True

	window = Lojick(grading)
	window.setFixedSize(window.genWidth(), window.genHeight())
	window.show()

	app.exec()
# }


if (__name__ == "__main__"): # {
	main()
# }