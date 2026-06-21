# -*- coding: utf-8 -*-
"""
GeoScan Ingeniería — Sitio web local en Flask.

Para ejecutar:
    pip install flask
    python app.py

Luego abre http://127.0.0.1:5000 en tu navegador.
"""
from flask import Flask, render_template, request, redirect, url_for, flash
from data import SERVICES, COURSES, EMPRESA, calcular_cotizacion

app = Flask(__name__)
app.secret_key = "geoscan-dev-secret"  # solo para uso local


@app.context_processor
def inject_globals():
    """Variables disponibles en todas las plantillas."""
    return {"empresa": EMPRESA, "servicios_nav": SERVICES}


@app.route("/")
def home():
    return render_template("home.html", servicios=SERVICES, cursos=COURSES)


@app.route("/servicios")
def servicios():
    return render_template("servicios.html", servicios=SERVICES)


@app.route("/servicios/<slug>")
def servicio_detalle(slug):
    servicio = SERVICES.get(slug)
    if not servicio:
        return render_template("404.html"), 404
    otros = [s for s in SERVICES.values() if s["slug"] != slug][:3]
    return render_template("servicio_detalle.html", s=servicio, otros=otros)


@app.route("/cursos")
def cursos():
    return render_template("cursos.html", cursos=COURSES)


@app.route("/cursos/<slug>")
def curso_detalle(slug):
    curso = next((c for c in COURSES if c["slug"] == slug), None)
    if not curso:
        return render_template("404.html"), 404
    otros = [c for c in COURSES if c["slug"] != slug][:3]
    return render_template("curso_detalle.html", c=curso, otros=otros)


@app.route("/proyectos")
def proyectos():
    return render_template("proyectos.html", servicios=SERVICES)


@app.route("/tecnologia")
def tecnologia():
    return render_template("tecnologia.html")


@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    enviado = False
    if request.method == "POST":
        enviado = True
    return render_template("contacto.html", enviado=enviado, servicios=SERVICES)


@app.route("/cotizador", methods=["GET", "POST"])
def cotizador():
    resultado = None
    servicio_sel = request.args.get("servicio", "fotogrametria")

    if request.method == "POST":
        servicio_sel = request.form.get("servicio")
        unidades = request.form.get("unidades", 0)
        urgencia = request.form.get("urgencia", "estandar")
        extras = request.form.getlist("extras")
        resultado = calcular_cotizacion(servicio_sel, unidades, urgencia, extras)

    if servicio_sel not in SERVICES:
        servicio_sel = "fotogrametria"

    return render_template(
        "cotizador.html",
        servicios=SERVICES,
        servicio_sel=servicio_sel,
        resultado=resultado,
    )


@app.route("/cotizador/enviar", methods=["POST"])
def cotizador_enviar():
    """Simula el envío de la cotización (en producción: email / CRM / WhatsApp API)."""
    nombre = request.form.get("nombre", "")
    return render_template("cotizador_enviado.html", nombre=nombre)


@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
