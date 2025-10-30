try:
    from PyPDF2 import PdfReader, PdfWriter
    from PyPDF2.generic import ByteStringObject, TextStringObject
    try:
        from PyPDF2 import ContentStream
    except ImportError:
        from PyPDF2.generic import ContentStream
    from PyPDF2._page import PageObject
except ImportError:
    # Fallback для старых версий PyPDF2
    from PyPDF2 import PdfFileReader as PdfReader, PdfFileWriter as PdfWriter
    from PyPDF2.generic import ByteStringObject, TextStringObject, ContentStream
    from PyPDF2.pdf import PageObject


# Let's do some monkey-patching...
def getContent(self):
    return self["/Contents"].getObject()
PageObject.getContent = getContent

def getContentStream(self):
    content = self.getContent()
    if not isinstance(content, ContentStream):
        content = ContentStream(content, self.pdf)
    return content
PageObject.getContentStream = getContentStream

def isTextType(data):
    return isinstance(data, str)

def getAllText(self):
    text = u""
    content = self.getContentStream()
    import pdb;pdb.set_trace()
    legalOperators = ["Tm", "TJ", "Tf", "Tj", "Td", "TD", "T*", "'", '"']
    for operands, operator in content.operations:
        if operator == "Tj":
            _text = operands[0]
            if isTextType(_text):
                text += _text
        elif operator == "T*":
            text += "\n"
        elif operator == "'":
            text += "\n"
            _text = operands[0]
            if isTextType(_text):
                text += operands[0]
        elif operator == '"':
            _text = operands[2]
            if isTextType(_text):
                text += "\n"
                text += _text
        elif operator == "TJ":
            for i in operands[0]:
                if isTextType(i):
                    text += i
    return text
PageObject.getAllText = getAllText

