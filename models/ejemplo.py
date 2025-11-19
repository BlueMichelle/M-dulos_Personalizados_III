# -*- coding: utf-8 -*-
from odoo import fields, models


class Ejemplo(models.Model):
    _name = "modelo_de_ejemplo"
    _description = "Modelo para hacer una prueba"

    name = fields.Char(string="Nombre")
