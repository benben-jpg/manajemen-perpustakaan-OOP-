class PerpustakaanError(Exception):
    """Induk semua kesalahan aturan bisnis."""

class AnggotaNonaktifError(PerpustakaanError): 
    pass      

class StokHabisError(PerpustakaanError): 
    pass            

class BatasPinjamError(PerpustakaanError): 
    pass          

class PinjamanGandaError(PerpustakaanError): 
    pass        

class PerpanjanganError(PerpustakaanError): 
    pass     

class DataTidakDitemukanError(PerpustakaanError): 
    pass

class ValidasiError(PerpustakaanError): 
    pass

class DataTerpakaiError(PerpustakaanError): 
    pass         