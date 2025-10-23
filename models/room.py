from odoo import models, fields

class Room(models.Model):
    _name = 'room.reservation.room'
    _description = 'Hotel Room'

    name = fields.Char(required=True)
    room_type = fields.Selection([
        ('single', 'Single'),
        ('double', 'Double'),
        ('suite', 'Suite')
    ], required=True)
    price_per_night = fields.Float(required=True)
    is_available = fields.Boolean(default=True)
