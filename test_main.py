from main import CentroMando
def test_pendientes_ordenadas_y_completar():
    c=CentroMando(); c.asignar("B","x","baja"); c.asignar("A","x","alta"); c.asignar("C","x","media")
    assert [t.titulo for t in c.pendientes()]==["A","C","B"]
    assert c.completar("A") and not c.completar("A")
    assert [t.titulo for t in c.pendientes()]==["C","B"]
def test_resumen_y_validacion():
    c=CentroMando(); c.agregar_unidad("U1"); c.agregar_unidad("U2","en mantenimiento"); c.alertar("x","alta")
    assert c.resumen()=={"operativas":1,"alertas":1,"pendientes":0}
    try: c.alertar("y","urgentísima"); assert False
    except ValueError: pass
if __name__=="__main__":
    test_pendientes_ordenadas_y_completar(); test_resumen_y_validacion(); print("OK 2 pruebas")
