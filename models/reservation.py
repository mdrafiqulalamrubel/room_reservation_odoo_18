from odoo import models, fields, api
from datetime import timedelta

class Reservation(models.Model):
    _name = 'room.reservation'
    _description = 'Room Reservation'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    customer_id = fields.Many2one('res.partner', string='Customer', required=True)
    room_id = fields.Many2one('room.reservation.room', string='Room', required=True)
    check_in = fields.Date(required=True)
    check_out = fields.Date(required=True)
    total_amount = fields.Float(string='Total', compute='_compute_total', store=True)
    invoice_id = fields.Many2one('account.move', string='Invoice', readonly=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('confirmed', 'Confirmed'),
        ('invoiced', 'Invoiced'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled')
    ], default='draft', tracking=True)

    @api.depends('check_in', 'check_out', 'room_id')
    def _compute_total(self):
        for rec in self:
            if rec.check_in and rec.check_out and rec.room_id:
                nights = (rec.check_out - rec.check_in).days
                rec.total_amount = nights * rec.room_id.price_per_night
            else:
                rec.total_amount = 0.0

    def action_confirm(self):
        self.state = 'confirmed'

    def action_create_invoice(self):
        invoice = self.env['account.move'].create({
            'partner_id': self.customer_id.id,
            'move_type': 'out_invoice',
            'invoice_line_ids': [(0, 0, {
                'name': f'Reservation for {self.room_id.name}',
                'quantity': 1,
                'price_unit': self.total_amount,
            })],
        })
        self.invoice_id = invoice.id
        self.state = 'invoiced'
        return {
            'name': 'Invoice',
            'type': 'ir.actions.act_window',
            'res_model': 'account.move',
            'view_mode': 'form',
            'res_id': invoice.id,
        }

    def action_mark_paid(self):
        self.state = 'paid'
