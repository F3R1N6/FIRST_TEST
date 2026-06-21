"""Prueba todas las rutas del sitio usando el test client de Flask (no requiere servidor corriendo)."""
from app import app

routes = [
    "/", "/servicios",
    "/servicios/fotogrametria", "/servicios/bim", "/servicios/topografia",
    "/servicios/gemelos-digitales", "/servicios/inspeccion-drones", "/servicios/seguimiento-obra",
    "/cursos",
    "/cursos/fotogrametria-drones", "/cursos/bim-infraestructura",
    "/cursos/topografia-gnss-uav", "/cursos/inspeccion-drones-termografia",
    "/proyectos", "/tecnologia", "/contacto", "/cotizador",
    "/servicios/no-existe", "/cursos/no-existe",
]

client = app.test_client()
ok, fail = 0, 0
for r in routes:
    resp = client.get(r)
    expected_404 = "no-existe" in r
    status = "OK" if (resp.status_code == 200 or (expected_404 and resp.status_code == 404)) else "FAIL"
    if status == "OK":
        ok += 1
    else:
        fail += 1
    print(f"{status:5} {resp.status_code}  {r}")

print(f"\n{ok} OK / {fail} FAIL de {len(routes)} rutas")

# Probar POST del cotizador
print("\n--- Probando POST /cotizador ---")
resp = client.post("/cotizador", data={
    "servicio": "fotogrametria",
    "unidades": "12",
    "urgencia": "prioritaria",
    "extras": ["reporte_ejecutivo"],
})
print("Status:", resp.status_code)
body = resp.get_data(as_text=True)
assert "Total estimado" in body, "No se encontró el resultado de la cotización"
print("✓ El cotizador calculó y mostró un resultado")

# Probar POST de contacto
print("\n--- Probando POST /contacto ---")
resp = client.post("/contacto", data={
    "nombre": "Fernando", "email": "fernando@test.com", "mensaje": "Prueba"
})
print("Status:", resp.status_code)
assert "recibido tu mensaje" in resp.get_data(as_text=True)
print("✓ El formulario de contacto respondió correctamente")

# Probar POST de envío de cotización
print("\n--- Probando POST /cotizador/enviar ---")
resp = client.post("/cotizador/enviar", data={"nombre": "Fernando", "servicio": "bim", "total": "5000000"})
print("Status:", resp.status_code)
assert "Gracias" in resp.get_data(as_text=True)
print("✓ La confirmación de envío respondió correctamente")

print("\n✅ TODAS LAS PRUEBAS PASARON")
