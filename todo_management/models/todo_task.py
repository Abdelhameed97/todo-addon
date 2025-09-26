from odoo import models, fields

class TodoTask(models.Model):
    _name = 'todo.task'
    _description = 'Task'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    task_name = fields.Char(tracking=1, required=1, size=15)
    assign_to = fields.Many2one('res.partner', required=1, tracking=1)
    description = fields.Text()
    due_date = fields.Date(required=1, tracking=1)
    status = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed')
    ], default='new', tracking=1)

    _sql_constraints=[
        ('unique_task_name', 'unique(task_name)', 'Task Already Exist!')
    ]

    def action_new(self):
        for rec in self:
            rec.status= 'new'
            print("Inside Action New")
        return rec

    def action_in_progress(self):
        for rec in self:
            rec.status= 'in_progress'
            print("Inside Action IN Progress")
        return rec

    def action_completed(self):
        for rec in self:
            rec.status= 'completed'
            print("Inside Action Completed")
        return rec