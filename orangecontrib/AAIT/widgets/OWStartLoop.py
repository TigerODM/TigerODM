import os
import sys
import Orange.data
from Orange.data import Domain, Table,  ContinuousVariable
from Orange.widgets.utils.signals import Input,Output
from Orange.widgets.widget import OWWidget
import numpy as np
from Orange.widgets.settings import Setting
from AnyQt.QtWidgets import QPushButton, QComboBox, QLabel, QCheckBox
from AnyQt.QtCore import QTimer

if "site-packages/Orange/widgets" in os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"):
    from Orange.widgets.orangecontrib.AAIT.utils.import_uic import uic
    from Orange.widgets.orangecontrib.AAIT.utils.unlink_table_domain import unlink_domain
    from Orange.widgets.orangecontrib.AAIT.utils import help_management
    from Orange.widgets.orangecontrib.AAIT.utils.loop_mode import LoopMode
else:
    from orangecontrib.AAIT.utils.import_uic import uic
    from orangecontrib.AAIT.utils.unlink_table_domain import unlink_domain
    from orangecontrib.AAIT.utils import help_management
    from orangecontrib.AAIT.utils.loop_mode import LoopMode

class LoopStartWidget(OWWidget):
    name = "Loop Start"
    description = "Widget to start a loop with data table input and output."
    icon = "icons/startloop.png"
    category = "AAIT - ALGORITHM"
    if "site-packages/Orange/widgets" in os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"):
        icon = "icons_dev/startloop.png"
    gui = os.path.join(os.path.dirname(os.path.abspath(__file__)), "designer/owstartloop.ui")
    want_control_area = False
    priority = 1010

    # Legacy settings: still read (old workflows) and still written (so an older
    # version of the add-on opening a new workflow keeps a sensible mode).
    str_iterate_still_nb_line_dont_change: str = Setting("False")
    str_iter_of_line_number: str = Setting("False")
    # New settings. UNSET means "workflow saved before loop_mode existed".
    loop_mode: int = Setting(LoopMode.UNSET)
    # Auto send: start the loop as soon as data arrives (old behaviour -> True by default)
    autosend: bool = Setting(True)

    class Inputs:
        data_in = Input("Data In", Orange.data.Table)
        # in_pointer = Input("End of the Loop Do-While", str, auto_summary=False)

    class Outputs:
        data_out = Output("Data Out", Orange.data.Table)
        out_pointer = Output("Begin of the Loop Do-While", str, auto_summary=False)

    def __init__(self):
        super().__init__()

        self.setFixedWidth(470)
        self.setFixedHeight(300)
        uic.loadUi(self.gui, self)
        self.comboBox_mode = self.findChild(QComboBox, 'comboBox_mode')
        self.label_mode_description = self.findChild(QLabel, 'label_mode_description')
        self.pushButton=self.findChild(QPushButton, 'pushButton')
        self.pushButton.clicked.connect(self.button_reintialise_action)

        # data received from upstream (kept intact so Run / Reset restart from it)
        self._input_data = None
        self._input_pending = False  # True = data received but loop not launched yet

        # Run button and Auto send checkbox (already in the .ui, disabled there)
        self.pushButton_send = self.findChild(QPushButton, 'pushButton_send')
        self.pushButton_send.setEnabled(True)
        self.pushButton_send.clicked.connect(self.button_run_action)
        self.checkBox_send = self.findChild(QCheckBox, 'checkBox_send')
        self.checkBox_send.setEnabled(True)
        self.checkBox_send.setChecked(bool(self.autosend))
        self.checkBox_send.toggled.connect(self.update_autosend)

        # Retro-compatibility: derive the mode from the legacy settings once
        if self.loop_mode not in LoopMode.ALL:
            self.loop_mode = LoopMode.from_legacy(self.str_iterate_still_nb_line_dont_change,
                                                  self.str_iter_of_line_number)
        self._sync_legacy_settings()

        for mode in LoopMode.ALL:
            self.comboBox_mode.addItem(LoopMode.LABELS[mode], mode)
            self.comboBox_mode.setItemData(self.comboBox_mode.count() - 1,
                                           LoopMode.DESCRIPTIONS[mode], 3)  # 3 = Qt.ToolTipRole
        self.comboBox_mode.setCurrentIndex(self.comboBox_mode.findData(self.loop_mode))
        self.comboBox_mode.currentIndexChanged.connect(self.update_loop_mode)

        self._update_mode_ui()

        self.iter = 0      # row-by-row modes: index of the next row to send
        self.round = 0     # whole-table modes: number of passes sent into the loop
        self.data = None
        self.ready=0

        QTimer.singleShot(0, lambda: help_management.override_help_action(self))

    def set_ready(self):
        self.ready=1

    def button_reintialise_action(self):
        """Reset the loop. With Auto send it restarts at once (old behaviour),
        otherwise it waits for Run."""
        self._cancel_pending_start()
        self._reset_progress()
        self.send_pointer()
        if self._input_data is None:
            return
        if self.autosend:
            self._start_loop()
        else:
            self._input_pending = True
            self.setStatusMessage("Reset - press Run to start")

    def button_run_action(self):
        """Start the loop from the data received from upstream."""
        if self._input_data is None:
            self.warning("No input data to run the loop on.")
            return
        self.warning("")
        self._cancel_pending_start()
        self._start_loop()

    def update_autosend(self, checked):
        self.autosend = bool(checked)
        # usual Orange behaviour: checking Auto send sends what is waiting
        if self.autosend and self._input_pending:
            self._start_loop()

    def _start_loop(self):
        self._input_pending = False
        self._reset_progress()
        self._receive_data(self._input_data)

    def _cancel_pending_start(self):
        """Invalidate the timers still waiting for ready == 1."""
        self._process_wait_token = getattr(self, "_process_wait_token", 0) + 1
        self._iter_wait_token = getattr(self, "_iter_wait_token", 0) + 1


    # ---------- mode management ----------
    def update_loop_mode(self, index):
        mode = self.comboBox_mode.itemData(index)
        if mode not in LoopMode.ALL:
            return
        self.loop_mode = int(mode)
        self._sync_legacy_settings()
        self._update_mode_ui()
        # a progress text from the previous mode makes no sense anymore
        self._reset_progress()

    def _sync_legacy_settings(self):
        (self.str_iterate_still_nb_line_dont_change,
         self.str_iter_of_line_number) = LoopMode.to_legacy(self.loop_mode)

    def _update_mode_ui(self):
        self.label_mode_description.setText(LoopMode.DESCRIPTIONS[self.loop_mode])

    @Inputs.data_in
    def set_data(self, dataset):
        """Data coming from upstream: a NEW loop starts (now, or on Run)."""
        self._cancel_pending_start()
        self._reset_progress()
        self._input_data = dataset
        self._input_pending = False
        if dataset is None:
            print("No data received.")
            return
        self.send_pointer()
        if self.autosend:
            self._start_loop()
        else:
            self._input_pending = True
            self.setStatusMessage("Data received - press Run to start")

    def loop_back(self, dataset):
        """Data sent back by End Loop (whole-table modes): the SAME loop continues,
        so the round counter is kept."""
        self._receive_data(dataset)

    def _receive_data(self, dataset):
        if dataset is None:
            print("No data received.")
            return
        self.send_pointer()
        self.error("")
        self.data=None
        if self.loop_mode == LoopMode.WHOLE_UNTIL_STABLE:
            self.data=dataset
            self._process_when_ready()
            return

        if LoopMode.is_row_by_row(self.loop_mode):
            self.data=dataset
            self._execute_iter_of_line_number_when_ready()
            return

        # LoopMode.WHOLE_UNTIL_ITER (default)
        error_code_check_iter_column=self.check_iter_column(dataset)
        if error_code_check_iter_column==1:
            self.data=self.add_iter_column(dataset)
        elif error_code_check_iter_column==0:
            self.data = dataset
        else:
            self.error("error remove iter column in input data!!!")
            return
        self._process_when_ready()

    def add_iter_column(self,in_data_orange):
        iter_var = ContinuousVariable("iter")
        new_domain = Domain(in_data_orange.domain.attributes + (iter_var,), in_data_orange.domain.class_var, in_data_orange.domain.metas)
        iter_values = np.ones((len(in_data_orange), 1))  # column of 1
        # merge
        new_X = np.hstack((in_data_orange.X, iter_values))
        return Table(new_domain, new_X, in_data_orange.Y, in_data_orange.metas)

    def check_iter_column(self,in_data_orange):
        """
        Checks the presence and validity of the variable 'iter' in in_data.

        Returns:
        - 0 if 'iter' exists and is continuous.
        - 1 if 'iter' is missing from the domain.
        - 2 if 'iter' exists but is not continuous.
        """
        # Check if "iter" exists in the domain
        if "iter" not in in_data_orange.domain:
            return 1  # "iter" does not exist

        iter_var = in_data_orange.domain["iter"]

        # Check if "iter" is continuous
        if not iter_var.is_continuous:
            return 2  # "iter" is not continuous

        return 0  # Everything is correct


    def get_nb_line(self):
        """Return the number of lines to be called from another widget."""
        return 0 if self.data is None else len(self.data)

    def get_iter(self):
        return self.iter

    def reinitialize_iter(self):
        self._reset_progress()

    # ---------- API used by End Loop ----------
    def get_loop_mode(self):
        return self.loop_mode

    # Legacy API (kept for older End Loop versions)
    def is_allow_to_change_line_number(self):
        """Return if we are allowed to change the number of line to be called from another widget."""
        return LoopMode.to_legacy(self.loop_mode)[0]

    def iter_of_line_number(self):
        return LoopMode.to_legacy(self.loop_mode)[1]

    def execute_iter_of_line_number(self):
        table = Table.from_table(domain=self.data.domain, source=self.data, row_indices=[self.iter])
        self.iter += 1
        self.update_progress()
        self.Outputs.data_out.send(unlink_domain(table))

    def get_column_name_and_type(self):
        """Return the name and type of 'data_in' to be called from another widget."""
        if self.data is None:
            return [[], []]
        column_names = []
        column_types = []

        for element in self.data.domain.variables + self.data.domain.metas:
            column_names.append(str(element.name))
            column_types.append(str(type(element)))
        return column_names, column_types

    def get_in_data(self):
        return self.data

    def _process_when_ready(self):
        """
        Robuste: n'exécute process_data() qu'une seule fois,
        même si appelée plusieurs fois avant ready == 1.
        """

        # Incrémente un token pour invalider les anciens timers
        self._process_wait_token = getattr(self, "_process_wait_token", 0) + 1
        token = self._process_wait_token

        def _tick():
            # Ignore les anciens callbacks
            if token != getattr(self, "_process_wait_token", 0):
                return

            if getattr(self, "data", None) is None:
                return

            if getattr(self, "ready", 0) == 1:
                # Consomme le token pour empêcher double exécution
                self._process_wait_token += 1
                self.process_data()
                return

            QTimer.singleShot(50, _tick)

        _tick()

    def _execute_iter_of_line_number_when_ready(self):
        """
        Robuste: n'exécute execute_iter_of_line_number() qu'une seule fois,
        même si cette fonction est appelée plusieurs fois avant ready==1.
        """
        # Incrémente un token à chaque "demande" (annule les anciens timers)
        self._iter_wait_token = getattr(self, "_iter_wait_token", 0) + 1
        token = self._iter_wait_token

        def _tick():
            # Ignore les callbacks obsolètes
            if token != getattr(self, "_iter_wait_token", 0):
                return

            if getattr(self, "data", None) is None:
                return

            if getattr(self, "ready", 0) == 1:
                # Consomme le token pour empêcher toute double exécution
                self._iter_wait_token += 1
                self.execute_iter_of_line_number()
                return

            QTimer.singleShot(100, _tick)

        _tick()



    def process_data(self):
        """Main process executed when data is available."""
        if self.data is not None:
            #new_data=copy.deepcopy(self.data)
            self.round += 1
            self.update_progress()
            self.Outputs.data_out.send(unlink_domain(self.data))  # Envoie les données en sortie
        else:
            print("No data sent.")


    def send_pointer(self):
        """Send a pointer to the current class for the loop."""
        pointer = str(id(self))
        self.Outputs.out_pointer.send(pointer)

    def update_progress(self):
        """Affiche l'avancement de la boucle.
        - ligne par ligne : on connait la fin -> "current/total - xx %"
        - table entiere   : on ne sait pas quand ca s'arrete -> juste le tour courant
        """
        if not LoopMode.is_row_by_row(self.loop_mode):
            self.setStatusMessage(f"Round {self.round} (running...)" if self.round else "")
            return
        total = 0 if self.data is None else len(self.data)
        if total == 0:
            self.setStatusMessage("")
            return
        current = min(self.iter, total)
        self.setStatusMessage(f"{current}/{total} - {100.0 * current / total:.0f} %")

    def _reset_progress(self):
        """Nouvelle boucle, fin de boucle ou changement de mode : on repart de zero."""
        self.iter = 0
        self.round = 0
        self.setStatusMessage("")

if __name__ == "__main__":
    from AnyQt.QtWidgets import QApplication

    app = QApplication(sys.argv)
    obj = LoopStartWidget()
    obj.show()
    if hasattr(app, "exec"):
        app.exec()
    else:
        app.exec_()
