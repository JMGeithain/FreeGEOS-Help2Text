##############################################################################
#
#  PROJEKT:       Help2Text 1.3 fuer FreeGEOS
#  DATEI:         help2t.gp
#
#  BESCHREIBUNG:  Geode-Parameter. Der Linker GLUE liest daraus, wie das
#                 Programm heisst, was es braucht und woraus es besteht.
#
##############################################################################

# Fester Name, unter dem das System das Programm kennt (hoechstens 8 Zeichen)
name     help2t.app

# Name, den der Datei-Manager anzeigt
longname "Help2Text"

# Kennung fuer das Symbol: vier Zeichen und die Nummer des Herstellers.
# 16506 ist die eigene Hersteller-ID von Johannes Moeller.
tokenchars "H2TX"
tokenid    16506

# Anwendung mit eigenem Prozess, laeuft nur einmal gleichzeitig
type   appl, process, single
class  H2TProcessClass
appobj H2TApp

# heapspace: ungefaehrer Speicherbedarf; daran entscheidet das System, ob noch
# Platz fuer das Programm ist.
# stack: in Byte. Groesser als ueblich (2000), weil WriteSendSaveAs und
# TransferAppendRuns groessere Strukturen als lokale Variablen anlegen.
heapspace 4000
stack     4000

# Bibliotheken: Kernel, Oberflaeche, C-Funktionen (strcpy, memcpy ...)
library geos
library ui
library ansic
# PKWARE-Bibliothek: Die Themen in Hilfedateien sind meist gepackt
library compress

# Ressourcen (Speicherbloecke) und ihre Eigenschaften
resource AppResource  ui-object
resource Interface    ui-object
resource ICONRESOURCE ui-object
# alle Meldungen, uebersetzbar im ResEdit
resource StringsUI    lmem read-only shared
# Programmcode: Hilfedatei lesen, Text aufbereiten, Assembler
resource ReadCode     code read-only shared
resource WriteCode    code read-only shared
resource DocMsgCode   code read-only shared

# Eigene Klassen von UI-Objekten muessen exportiert werden
export H2TApplicationClass
export H2TSourceSelectorClass
