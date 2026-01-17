# -*- coding: utf-8 -*-
# from odoo import http


# class DbSchool(http.Controller):
#     @http.route('/db_school/db_school', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/db_school/db_school/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('db_school.listing', {
#             'root': '/db_school/db_school',
#             'objects': http.request.env['db_school.db_school'].search([]),
#         })

#     @http.route('/db_school/db_school/objects/<model("db_school.db_school"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('db_school.object', {
#             'object': obj
#         })

