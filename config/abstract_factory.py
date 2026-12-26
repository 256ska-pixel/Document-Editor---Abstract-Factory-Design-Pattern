from abc import ABC,abstractmethod
from .document_parser import *
from .printer import *
from .processor import *

class DocumentFactory(ABC):
    @abstractmethod
    def create_parser(self):
        pass

    @abstractmethod
    def create_processor(self):
        pass 

    @abstractmethod
    def create_printer(self):
        pass

    @abstractmethod
    def supports_type(self):
        pass

class TextDocumentFactory(DocumentFactory):
    def __init__(self):
        self.document_processor = TextDocumentProcessor('')
        self.document_parser = TextDocumentParser('')
        self.printer = TextDocumentPrinter(self.document_processor)

    def create_parser(self,path):
        self.document_parser.path = path
        return self.document_parser

    def create_processor(self,document_name):
        self.document_processor.document_name = document_name
        return self.document_processor

    def create_printer(self,document_processor):
        self.printer.processor = document_processor
        return self.printer

    def supports_type(self):
        return self.document_parser.supports_type()

class SpreadsheetDocumentFactory(DocumentFactory):
    def __init__(self):
        self.document_processor = SpreadsheetDocumentProcessor('')
        self.document_parser = SpreadsheetDocumentParser('')
        self.printer = SpreadsheetDocumentPrinter(self.document_processor)

    def create_parser(self,path):
        self.document_parser.path = path
        return self.document_parser

    def create_processor(self,document_name):
        self.document_processor.document_name = document_name
        return self.document_processor

    def create_printer(self,document_processor):
        self.printer.processor = document_processor
        return self.printer

    def supports_type(self):
        return self.document_parser.supports_type()

