import os
import sys

import Orange.data
from AnyQt.QtWidgets import QApplication, QPushButton
from Orange.data import StringVariable
from Orange.widgets.utils.signals import Input, Output
from AnyQt.QtWidgets import QCheckBox, QLineEdit, QSpinBox
from Orange.widgets.settings import Setting
from AnyQt.QtCore import QTimer
from pathlib import Path
import numpy as np
import pandas as pd
if "site-packages/Orange/widgets" in os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"):
    from Orange.widgets.orangecontrib.AAIT.utils import base_widget, help_management
    from Orange.widgets.orangecontrib.AAIT.utils.initialize_from_ini import apply_modification_from_python_file
else:
    from orangecontrib.AAIT.utils import base_widget, help_management
    from orangecontrib.AAIT.utils.initialize_from_ini import apply_modification_from_python_file


@apply_modification_from_python_file(filepath_original_widget=__file__)
class OWFileWithPath(base_widget.BaseListWidget):
    name = "File with Path"
    category = "AAIT - TOOLBOX"
    description = "Load some tabular data specified with a filepath ('.../data/example.xlsx')."
    icon = "icons/owfilewithpath.svg"
    if "site-packages/Orange/widgets" in os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"):
        icon = "icons_dev/owfilewithpath.svg"
    gui = os.path.join(os.path.dirname(os.path.abspath(__file__)), "designer/owfilewithpath.ui")
    want_control_area = False
    priority = 1060

    # Settings
    selected_column_name = Setting("path")

    class Inputs:
        filepath = Input("Path", str, auto_summary=False)
        path_table = Input("Path Table", Orange.data.Table)

    class Outputs:
        data = Output("Data", Orange.data.Table)

    strloadAsString: str = Setting('False')
    strloadWithPandaReader: str = Setting('False')
    strRenameColumns: str = Setting('False')
    # Feuille Excel : nom saisi dans l'interface (vide = comportement par défaut)
    strSheetName: str = Setting('')
    # Nom de la colonne optionnelle de la Path Table contenant la feuille
    strSheetColumnName: str = Setting('sheet')
    # Nombre de lignes et colonnes à ignorer (0 = aucun skip)
    intSkipRows: int = Setting(0)
    intSkipCols: int = Setting(0)

    EXCEL_EXTENSIONS_STANDARD = {".xlsx", ".xls"}
    EXCEL_EXTENSIONS_PANDAS = {".xlsx", ".xls", ".xlsm", ".xlsb", ".ods"}

    @Inputs.filepath
    def set_filepath(self, in_filepath):
        if in_filepath is not None:
            self.filepath = in_filepath
            self.run()

    @Inputs.path_table
    def set_path_table(self, in_path_table):
        self.in_path_table = in_path_table
        if self.in_path_table is None:
            self.Outputs.data.send(None)
            return
        if self.in_path_table is not None:
            self.var_selector.add_variables(self.in_path_table.domain)
            self.var_selector.select_variable_by_name(self.selected_column_name)

            self.filepath = in_path_table[0][self.selected_column_name].value
            self.run()

        if self.autorun:
            self.run()


    def __init__(self):
        super().__init__()
        # Qt Management
        #uic.loadUi(self.gui, self)
        self.setFixedWidth(500)
        self.setFixedHeight(495)
        self.checkbox_interface = self.findChild(QCheckBox, 'checkBox')
        self.checkbox_panda = self.findChild(QCheckBox, 'checkBox_2')


        if self.strloadAsString!="True":
            self.checkbox_interface.setChecked(False)
        else:
            self.checkbox_interface.setChecked(True)

        if self.strloadWithPandaReader != "True":
            self.checkbox_panda.setChecked(False)
        else:
            self.checkbox_panda.setChecked(True)


        self.checkbox_interface.stateChanged.connect(self.on_checkbox_toggled)
        self.checkbox_panda.stateChanged.connect(self.on_checkbox_panda_toggled)
        self.checkbox_rename = self.findChild(QCheckBox, 'checkBox_rename_cols')
        if self.strRenameColumns == "False":
            self.checkbox_rename.setChecked(False)
        else:
            self.checkbox_rename.setChecked(True)
        self.checkbox_rename.stateChanged.connect(self.on_checkbox_rename_toggled)

        # Feuille Excel
        self.lineEdit_sheet = self.findChild(QLineEdit, 'lineEdit_sheet')
        self.lineEdit_sheet.setText(self.strSheetName)
        self.lineEdit_sheet.textChanged.connect(self.on_sheet_name_changed)
        self.lineEdit_sheet_column = self.findChild(QLineEdit, 'lineEdit_sheet_column')
        self.lineEdit_sheet_column.setText(self.strSheetColumnName)
        self.lineEdit_sheet_column.textChanged.connect(self.on_sheet_column_changed)

        # Skip lignes / colonnes
        self.spinBox_skip_rows = self.findChild(QSpinBox, 'spinBox_skip_rows')
        self.spinBox_skip_rows.setValue(self.intSkipRows)
        self.spinBox_skip_rows.valueChanged.connect(self.on_skip_rows_changed)
        self.spinBox_skip_cols = self.findChild(QSpinBox, 'spinBox_skip_cols')
        self.spinBox_skip_cols.setValue(self.intSkipCols)
        self.spinBox_skip_cols.valueChanged.connect(self.on_skip_cols_changed)

        # Data Management
        self.filepath = None
        self.in_path_table = None
        self.data = None
        self.autorun = True
        self.post_initialized()

        self.pushButton_run = self.findChild(QPushButton, 'pushButton_send')
        self.pushButton_run.clicked.connect(self.run)
        QTimer.singleShot(0, lambda: help_management.override_help_action(self))
    def on_checkbox_toggled(self):
        if self.checkbox_interface.isChecked():
            self.strloadAsString="True"
        else:
            self.strloadAsString="False"

    def on_checkbox_panda_toggled(self):
        if self.checkbox_panda.isChecked():
            self.strloadWithPandaReader="True"
        else:
            self.strloadWithPandaReader="False"

    def on_checkbox_rename_toggled(self):
        if self.checkbox_rename.isChecked():
            self.strRenameColumns = "True"
        else:
            self.strRenameColumns = "False"

    def on_sheet_name_changed(self, text):
        self.strSheetName = text

    def on_sheet_column_changed(self, text):
        self.strSheetColumnName = text

    def on_skip_rows_changed(self, value):
        self.intSkipRows = value

    def on_skip_cols_changed(self, value):
        self.intSkipCols = value

    def resolve_sheet(self):
        """
        Détermine la feuille Excel à lire :
        1) la colonne de feuille de la Path Table si elle existe et n'est pas vide,
        2) sinon le champ de l'interface,
        3) sinon None (comportement par défaut du lecteur).
        """
        column_name = self.strSheetColumnName.strip()
        if self.in_path_table is not None and len(self.in_path_table) > 0 \
                and column_name and column_name in self.in_path_table.domain:
            var = self.in_path_table.domain[column_name]
            value = self.in_path_table[0][var]
            text = self.safe_repr_val(var, value, missing_as_empty=True).strip()
            if text:
                return text
        text = self.strSheetName.strip()
        return text or None

    def safe_repr_val(self, var, val, missing_as_empty=False):
        """
        Version robuste de var.repr_val(val) :
        - gère les valeurs NaN/Inf
        - gère les erreurs de datetime.fromtimestamp (OSError invalid argument)
        """
        try:
            if var.is_string:
                s = var.str_val(val)  # pas de guillemets
            else:
                s = var.repr_val(val)
            if missing_as_empty and s == "?":
                return ""
            return s
        except (ValueError, OverflowError, OSError):
            # cas des TimeVariable avec timestamp invalide
            return "" if missing_as_empty else "?"

    def table_as_strings(self, t: Orange.data.Table) -> Orange.data.Table:
        missing_as_empty=True # si on passe a True on met "" à la place de ?
        dom = t.domain

        # 2) Toutes les variables d'origine
        all_vars = list(dom.attributes) + list(dom.class_vars) + list(dom.metas)

        # 3) Créer des StringVariable correspondantes
        new_metas = tuple(Orange.data.StringVariable(v.name) for v in all_vars)

        # 4) Domaine final : que des metas
        new_domain = Orange.data.Domain([], None, new_metas)

        # 5) Créer table vide
        t_str = Orange.data.Table.from_domain(new_domain, len(t))

        # 6) Remplissage sécurisé
        for j, src_var in enumerate(all_vars):
            col_data = t.get_column(src_var)
            text_vals = [self.safe_repr_val(src_var, v, missing_as_empty) for v in col_data]
            t_str.metas[:, j] = text_vals

        # 7) Métadonnées
        t_str.name = t.name
        t_str.ids = t.ids
        t_str.attributes = dict(getattr(t, "attributes", {}))

        return t_str

    def make_unique_column_names(self, raw_names):
        seen = {}
        result = []
        for idx, name in enumerate(raw_names):
            base = str(name).strip() if name is not None else ""
            if not base:
                base = f"Column {idx + 1}"
            count = seen.get(base, 0)
            seen[base] = count + 1
            result.append(base if count == 0 else f"{base}_{count}")
        return result

    def skip_cols_on_table(self, table: Orange.data.Table, skip_cols: int) -> Orange.data.Table:
        if skip_cols <= 0:
            return table

        dom = table.domain
        n_attr = len(dom.attributes)
        n_class = len(dom.class_vars)
        n_meta = len(dom.metas)
        total_cols = n_attr + n_class + n_meta

        if skip_cols >= total_cols:
            empty_domain = Orange.data.Domain([], None, [])
            empty_table = Orange.data.Table.from_domain(empty_domain, len(table))
            empty_table.name = table.name
            empty_table.ids = table.ids
            empty_table.attributes = dict(getattr(table, "attributes", {}))
            return empty_table

        rem = skip_cols
        drop_attr = min(rem, n_attr)
        rem -= drop_attr
        drop_class = min(rem, n_class)
        rem -= drop_class
        drop_meta = min(rem, n_meta)

        new_attrs = dom.attributes[drop_attr:]
        new_class = dom.class_vars[drop_class:]
        new_metas = dom.metas[drop_meta:]

        new_domain = Orange.data.Domain(new_attrs, new_class, new_metas)
        return table.transform(new_domain)

    def apply_skip_standard_table(self, table: Orange.data.Table, skip_rows: int, skip_cols: int) -> Orange.data.Table:
        """
        Applique le skip sur une table chargée par Orange :
        - Si skip_rows > 0 : la ligne 0 du fichier ayant déjà été lue comme en-tête par Orange,
          on saute les (skip_rows - 1) premières lignes de données et la ligne suivante
          devient le nouvel en-tête des colonnes.
        - Si skip_cols > 0 : ignore les skip_cols premières colonnes.
        """
        result = table

        if skip_rows > 0:
            dom = result.domain
            all_vars = list(dom.attributes) + list(dom.class_vars) + list(dom.metas)
            n_cols = len(all_vars)
            n_data_rows = len(result)

            # L'ancien en-tête d'Orange correspond à la ligne brute 0 ;
            # la ligne brute `skip_rows` est donc l'index `skip_rows - 1` dans `result`.
            header_idx = skip_rows - 1

            if header_idx >= n_data_rows:
                empty_domain = Orange.data.Domain([], None, [])
                empty_table = Orange.data.Table.from_domain(empty_domain, 0)
                empty_table.name = result.name
                return empty_table

            # Extraction des valeurs brutes en texte pour reconstruire les colonnes avec le bon en-tête
            raw_cols = []
            for src_var in all_vars:
                col_data = result.get_column(src_var)
                raw_cols.append([self.safe_repr_val(src_var, v, missing_as_empty=True) for v in col_data])

            raw_header = [raw_cols[j][header_idx] for j in range(n_cols)]
            col_names = self.make_unique_column_names(raw_header)

            data_start = header_idx + 1
            n_remaining = n_data_rows - data_start

            # Tentative de préservation des types (numérique vs texte) et mise en metas des colonnes texte
            attrs = []
            metas = []
            attr_cols = []
            meta_cols = []

            for j, col_name in enumerate(col_names):
                vals = raw_cols[j][data_start:]
                num_vals = []
                is_numeric = n_remaining > 0
                for s in vals:
                    s_clean = s.strip()
                    if s_clean == "":
                        num_vals.append(np.nan)
                    else:
                        try:
                            num_vals.append(float(s_clean.replace(",", ".")))
                        except ValueError:
                            is_numeric = False
                            break

                if is_numeric:
                    attrs.append(Orange.data.ContinuousVariable(col_name))
                    attr_cols.append(np.array(num_vals, dtype=float))
                else:
                    metas.append(Orange.data.StringVariable(col_name))
                    meta_cols.append(np.array(vals, dtype=object))

            new_domain = Orange.data.Domain(attrs, None, metas)
            X = np.column_stack(attr_cols) if attr_cols else np.empty((n_remaining, 0), dtype=float)
            metas_arr = np.column_stack(meta_cols) if meta_cols else None

            result = Orange.data.Table.from_numpy(new_domain, X=X, Y=None, metas=metas_arr)
            result.name = table.name

        if skip_cols > 0:
            result = self.skip_cols_on_table(result, skip_cols)

        return result

    def load_table_standard(self, filepath: str, sheet=None, skip_rows: int = 0, skip_cols: int = 0) -> Orange.data.Table:
        """
        Charge un fichier avec le lecteur standard d'Orange.
        La feuille n'est transmise que pour les fichiers Excel.
        Renvoie None (avec message d'erreur) en cas d'échec.
        """
        extension = Path(filepath).suffix.lower()
        try:
            if sheet is not None and extension in self.EXCEL_EXTENSIONS_STANDARD:
                t = Orange.data.Table.from_file(filepath, sheet=sheet)
            else:
                t = Orange.data.Table.from_file(filepath)
            return self.apply_skip_standard_table(t, skip_rows, skip_cols)
        except Exception as e:
            if sheet is not None and extension in self.EXCEL_EXTENSIONS_STANDARD:
                self.error(f'Failed to load sheet "{sheet}" with standard reader: {e}')
            else:
                self.error(f"Failed to load file with standard reader: {e}")
            return None

    def load_table_as_strings(self, filepath: str, sheet=None, skip_rows: int = 0, skip_cols: int = 0) -> Orange.data.Table:
        """
        Charge un fichier Orange et renvoie un Table où toutes les colonnes
        (features, class, metas) sont converties en StringVariable et placées en metas.
        """
        t = self.load_table_standard(filepath, sheet, skip_rows=skip_rows, skip_cols=skip_cols)
        if t is None:
            return None
        return self.table_as_strings(t)

    def load_table_with_pandas_as_strings(
            self,
            filepath: str,
            sheet=None,
            skip_rows: int = 0,
            skip_cols: int = 0
    ) -> Orange.data.Table:
        """
        Charge un fichier avec pandas et renvoie une table Orange dont toutes
        les colonnes sont des StringVariable placées dans les métadonnées.

        Les valeurs manquantes sont remplacées par une chaîne vide "".

        Formats pris en charge :
            - CSV : .csv
            - TSV / texte tabulé : .tsv, .tab
            - Excel : .xlsx, .xls, .xlsm, .xlsb, .ods
            - JSON : .json
            - JSON Lines : .jsonl, .ndjson
            - Parquet : .parquet
            - Feather : .feather
            - Pickle pandas : .pkl, .pickle
            - HTML : .html, .htm
            - XML : .xml
        """
        path = Path(filepath)
        extension = path.suffix.lower()
        skiprows_arg = skip_rows if skip_rows > 0 else None
        try:
            if extension == ".csv":
                with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                    for _ in range(skip_rows):
                        f.readline()
                    first_line = f.readline()

                # Choix du séparateur le plus fréquent
                sep = max((";", ",", "\t", "|"), key=first_line.count)

                df = pd.read_csv(
                    filepath,
                    sep=sep,
                    engine="c",
                    dtype=str,
                    keep_default_na=False,
                    on_bad_lines="error",
                    skiprows=skiprows_arg,
                )

            elif extension in {".tsv", ".tab"}:
                df = pd.read_csv(
                    filepath,
                    sep="\t",
                    dtype=str,
                    keep_default_na=False,
                    skiprows=skiprows_arg,
                )

            elif extension in self.EXCEL_EXTENSIONS_PANDAS:
                # sheet_name=0 : première feuille (comportement par défaut de pandas)
                df = pd.read_excel(
                    filepath,
                    sheet_name=sheet if sheet is not None else 0,
                    dtype=str,
                    keep_default_na=False,
                    skiprows=skiprows_arg,
                )

            elif extension == ".json":
                df = pd.read_json(
                    filepath,
                    dtype=False
                )
                if skip_rows > 0:
                    if skip_rows - 1 < len(df):
                        new_header = self.make_unique_column_names(df.iloc[skip_rows - 1].tolist())
                        df = df.iloc[skip_rows:].reset_index(drop=True)
                        df.columns = new_header
                    else:
                        df = df.iloc[0:0]

            elif extension in {".jsonl", ".ndjson"}:
                df = pd.read_json(
                    filepath,
                    lines=True,
                    dtype=False
                )
                if skip_rows > 0:
                    if skip_rows - 1 < len(df):
                        new_header = self.make_unique_column_names(df.iloc[skip_rows - 1].tolist())
                        df = df.iloc[skip_rows:].reset_index(drop=True)
                        df.columns = new_header
                    else:
                        df = df.iloc[0:0]

            elif extension == ".parquet":
                df = pd.read_parquet(filepath)
                if skip_rows > 0:
                    if skip_rows - 1 < len(df):
                        new_header = self.make_unique_column_names(df.iloc[skip_rows - 1].tolist())
                        df = df.iloc[skip_rows:].reset_index(drop=True)
                        df.columns = new_header
                    else:
                        df = df.iloc[0:0]

            elif extension == ".feather":
                df = pd.read_feather(filepath)
                if skip_rows > 0:
                    if skip_rows - 1 < len(df):
                        new_header = self.make_unique_column_names(df.iloc[skip_rows - 1].tolist())
                        df = df.iloc[skip_rows:].reset_index(drop=True)
                        df.columns = new_header
                    else:
                        df = df.iloc[0:0]

            elif extension in {".pkl", ".pickle"}:
                df = pd.read_pickle(filepath)
                if isinstance(df, Orange.data.Table):
                    df_skipped = self.apply_skip_standard_table(df, skip_rows, skip_cols)
                    return self.table_as_strings(df_skipped)
                if skip_rows > 0:
                    if skip_rows - 1 < len(df):
                        new_header = self.make_unique_column_names(df.iloc[skip_rows - 1].tolist())
                        df = df.iloc[skip_rows:].reset_index(drop=True)
                        df.columns = new_header
                    else:
                        df = df.iloc[0:0]

            elif extension in {".html", ".htm"}:
                tables = pd.read_html(filepath, skiprows=skiprows_arg)

                if not tables:
                    raise ValueError(
                        f"No HTML table was found in the file: {filepath}"
                    )

                # On utilise la première table trouvée dans le fichier HTML.
                df = tables[0]

            elif extension == ".xml":
                df = pd.read_xml(filepath)
                if skip_rows > 0:
                    if skip_rows - 1 < len(df):
                        new_header = self.make_unique_column_names(df.iloc[skip_rows - 1].tolist())
                        df = df.iloc[skip_rows:].reset_index(drop=True)
                        df.columns = new_header
                    else:
                        df = df.iloc[0:0]

            else:
                self.error(f"Unsupported pandas file format: {extension or '(no extension)'}")
                return None
        except Exception as e:
            if sheet is not None and extension in self.EXCEL_EXTENSIONS_PANDAS:
                self.error(f'Failed to load sheet "{sheet}" with pandas reader: {e}')
            else:
                self.error(f"Failed to load file with pandas reader: {e}")
            return None

        # Skip des premières colonnes
        if skip_cols > 0:
            df = df.iloc[:, skip_cols:]

        # Certains lecteurs pandas ne prennent pas en charge dtype=str ou
        # keep_default_na=False. On harmonise donc toutes les données ici.
        df = df.fillna("")

        # Conversion de chaque valeur en chaîne, sans transformer les chaînes
        # vides en "nan", "None" ou "<NA>".
        for column in df.columns:
            df[column] = df[column].map(
                lambda value: "" if pd.isna(value) else str(value)
            )

        # Orange exige des noms de variables sous forme de chaînes.
        column_names = [str(column) for column in df.columns]

        new_metas = tuple(
            Orange.data.StringVariable(column_name)
            for column_name in column_names
        )

        new_domain = Orange.data.Domain(
            [],
            None,
            new_metas
        )

        metas_array = df.to_numpy(dtype=object)

        t_str = Orange.data.Table.from_numpy(
            new_domain,
            X=np.empty((len(df), 0), dtype=float),
            Y=None,
            metas=metas_array
        )

        t_str.name = path.stem

        return t_str


    def force_rename_columns(self, table: Orange.data.Table) -> Orange.data.Table:
        def clone_var(var, new_name):
            # Recréer la variable avec le nouveau nom selon son type
            if var.is_discrete:
                new_var = Orange.data.DiscreteVariable(new_name, values=var.values)
            else:
                new_var = type(var)(new_name)

            new_var.attributes = var.attributes.copy()
            return new_var

        dom = table.domain
        attrs, cvars, metas = [], [], []
        idx = 1

        for var in dom.attributes:
            attrs.append(clone_var(var, f"col_{idx}"))
            idx += 1

        for var in dom.class_vars:
            cvars.append(clone_var(var, f"col_{idx}"))
            idx += 1

        for var in dom.metas:
            metas.append(clone_var(var, f"col_{idx}"))
            idx += 1

        new_domain = Orange.data.Domain(attrs, cvars, metas)
        W = table.W if table.has_weights() else None

        new_table = Orange.data.Table.from_numpy(new_domain, table.X, table.Y, table.metas, W)
        new_table.name = table.name
        new_table.ids = table.ids
        new_table.attributes = dict(getattr(table, "attributes", {}))
        return new_table

    def run(self):
        self.error("")
        self.warning("")
        if self.strloadAsString!="False" and self.strloadWithPandaReader!="False":
            self.error("Only Standard or Pandas can be selected")
            self.Outputs.data.send(None)
            return

        if self.filepath is None:
            self.Outputs.data.send(None)
            return

        self.filepath = self.filepath.strip('"')
        if not os.path.exists(self.filepath):
            self.error("error input file doesn t exist")
            self.Outputs.data.send(None)
            return
        if self.in_path_table is not None:
              # Verification of in_data
            if not self.selected_column_name in self.in_path_table.domain:
                self.warning(f'Previously selected column "{self.selected_column_name}" does not exist in your data.')
                self.Outputs.data.send(None)
                return

            if not isinstance(self.in_path_table.domain[self.selected_column_name], StringVariable):
                self.error('You must select a text variable.')
                self.Outputs.data.send(None)
                return

        sheet = self.resolve_sheet()

        if self.strloadAsString!="False":
            out_data = self.load_table_as_strings(self.filepath, sheet, self.intSkipRows, self.intSkipCols)
        elif self.strloadWithPandaReader!="False":
            out_data = self.load_table_with_pandas_as_strings(self.filepath, sheet, self.intSkipRows, self.intSkipCols)
        else:
            out_data = self.load_table_standard(self.filepath, sheet, self.intSkipRows, self.intSkipCols)

        # Échec du chargement : le message d'erreur a déjà été affiché
        if out_data is None:
            self.Outputs.data.send(None)
            return

        if self.strRenameColumns != "False":
            out_data = self.force_rename_columns(out_data)

        out_data.name = self.filepath
        self.Outputs.data.send(out_data)


    def post_initialized(self):
        pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    my_widget = OWFileWithPath()
    my_widget.show()
    if hasattr(app, "exec"):
        app.exec()
    else:
        app.exec_()