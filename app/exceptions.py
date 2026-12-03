"""Exception khusus aturan bisnis perpustakaan."""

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
    
class AutentikasiError(PerpustakaanError): 
    pass         

class AksesDitolakError(PerpustakaanError): 
    pass         

class PengajuanError(PerpustakaanError): 
    pass            
