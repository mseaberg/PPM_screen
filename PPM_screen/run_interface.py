import warnings
#from pyqtgraph.Qt import QtGui, QtWidgets
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt, QCoreApplication
import sys
import argparse

def process_cl_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('-c', '--camera', action='store')

    parsed_args, unparsed_args = parser.parse_known_args()
    return parsed_args, unparsed_args

if __name__ == '__main__':

    parsed_args, unparsed_args = process_cl_args()
    warnings.filterwarnings('ignore', '.*output shape of zoom.*')

    qt_args = sys.argv[:1] + unparsed_args
    #QCoreApplication.setAttribute(Qt.AA_ShareOpenGLContexts)
    app = QApplication(qt_args)

    from PPM_interface import PPM_Interface

    thisapp = PPM_Interface(args=parsed_args)
    thisapp.show()
    sys.exit(app.exec_())
