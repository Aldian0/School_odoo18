# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class db_school(models.Model):
#     _name = 'db_school.db_school'
#     _description = 'db_school.db_school'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

