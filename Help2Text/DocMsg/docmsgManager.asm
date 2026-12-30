COMMENT @%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

PROJEKT:        Help2Text 1.3.1 fuer FreeGEOS
MODUL:          DocMsg - Ergaenzung zum Modul Write (h2geow.goh)
DATEI:          docmsgManager.asm

BESCHREIBUNG:
        Nimmt MSG_GEN_DOCUMENT_SAVE_AS fuer ein anderes Programm auf.

        Aus GOC heraus geht das nicht: "record" kopiert hoechstens 126 Byte
        einer Parameterstruktur, DocumentCommonParams ist wegen des Pfades
        laenger. ObjMessage selbst kennt diese Grenze nicht.

        C-Prototyp in h2geow.goh:
            extern EventHandle _pascal RecordSaveAs(DocumentCommonParams *docParams);

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%@

include stdapp.def

	SetGeosConvention

DocMsgCode	segment resource

COMMENT @%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%
		RECORDSAVEAS
%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%

PARAMETER:	docParams - Zeiger auf DocumentCommonParams; die Struktur
		      muss eine lokale Variable sein (auf dem Stack liegen)
RUECKGABE:	ax - EventHandle der aufgenommenen Nachricht
VERAENDERT:	bx, cx, dx

HINWEISE:	ObjMessage kopiert die Struktur vom Stack in die Nachricht.
		Danach wird sie hier nicht mehr gebraucht. Weil bp dafuer auf
		die Struktur zeigen muss, sind Parameter und lokale Variablen
		zwischen push bp und pop bp nicht erreichbar.

%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%@
RECORDSAVEAS	proc	far	docParams:fptr.DocumentCommonParams
		uses	si, di
		.enter
		mov	bx, segment GenDocumentClass
		mov	si, offset GenDocumentClass	;Nachricht fuer diese Klasse
		mov	ax, MSG_GEN_DOCUMENT_SAVE_AS
		mov	dx, size DocumentCommonParams	;so viel vom Stack kopieren
		mov	di, mask MF_RECORD or mask MF_STACK
		push	bp
		mov	bp, docParams.offset			;ss:bp = Struktur
		call	ObjMessage			;di = EventHandle
		pop	bp
		mov	ax, di
		.leave
		ret
RECORDSAVEAS	endp
	public	RECORDSAVEAS

DocMsgCode	ends

	SetDefaultConvention
