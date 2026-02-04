from odoo import models, fields, api


class AcademyCourse(models.Model):
    _name = 'academy.course'
    _description = 'Curso'

    name = fields.Char(string='Nombre', required=True)
    price = fields.Float(string='Precio')
    student_ids = fields.One2many('academy.student', 'course_id', string='Alumnos')
    student_count = fields.Integer(string='Número de alumnos', compute='_compute_student_count', store=True)
    students_list = fields.Char(string='Alumnos (lista)', compute='_compute_students_list')

    @api.depends('student_ids')
    def _compute_student_count(self):
        for rec in self:
            rec.student_count = len(rec.student_ids)

    @api.depends('student_ids.name')
    def _compute_students_list(self):
        for rec in self:
            rec.students_list = ', '.join(rec.student_ids.mapped('name')) if rec.student_ids else ''
