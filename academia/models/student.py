from odoo import models, fields, api


class AcademyStudent(models.Model):
    _name = 'academy.student'
    _description = 'Alumno'

    name = fields.Char(string='Nombre', required=True)
    age = fields.Integer(string='Edad')
    course_id = fields.Many2one('academy.course', string='Curso')
    coste_curso = fields.Float(string='Coste curso', compute='_compute_coste', store=True)

    @api.depends('course_id', 'course_id.price')
    def _compute_coste(self):
        for rec in self:
            if rec.course_id and rec.course_id.price:
                rec.coste_curso = rec.course_id.price + 100.0
            elif rec.course_id:
                rec.coste_curso = 100.0
            else:
                rec.coste_curso = 0.0
