{
    'name': 'Room Reservation',
    'version': '1.0',
    'summary': 'Hotel Room Reservation System',
    'description': 'Manage hotel room bookings with check-in/out and payment tracking.',
    'author': 'Your Name',
    'category': 'Hospitality',
    'depends': ['base', 'mail', 'account'],
    'data': [
        'security/ir.model.access.csv',
        'views/room_views.xml',
        'views/reservation_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': True,
}
