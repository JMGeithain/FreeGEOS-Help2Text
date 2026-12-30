##############################################################################
#
#  PROJEKT:   Help2Text 1.3.1 fuer FreeGEOS
#  DATEI:     local.mk  -  Ergaenzung zum Makefile, das mkmf erzeugt
#
##############################################################################

# Kurzer Name, damit auch die Fehlerpruef-Version "help2tec" mit 8 Zeichen
# auskommt
GEODE = help2t

# Gibt es einen Unterordner mit Assembler-Code (DocMsg), sucht mkmf nicht mehr
# von selbst nach .goc-Dateien. Darum stehen hier alle Teile einzeln:
# OBJS fuer die normale, EOBJS fuer die Fehlerpruef-Version.
OBJS  = DocMsg.obj help2t.obj
EOBJS := $(OBJS:S,.obj$,.eobj,g)

#include <$(SYSMAKEFILE)>
