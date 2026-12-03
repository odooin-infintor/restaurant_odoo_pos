{
    'name': "Restaurant Food Ordering Mobile App for Odoo POS",
    'summary': "Restaurant food ordering mobile app for Odoo POS. App orders sync instantly with POS, kitchen screen and reports.",
    'description': """
        Restaurant Food Ordering Mobile App for Odoo POS
        ================================================
        Give your customers a branded mobile app to browse the menu, add items to
        the cart, apply deals and place orders. Every order is stored as a Point of
        Sale order, so it shows up in your restaurant POS, kitchen flow and standard
        Point of Sale reports.
    """,
    'category': 'Point of Sale',
    'sequence': 10,
    'version': '19.0.1.0.1',
    'license': 'Other proprietary',
    'author': "Infintor Solutions",
    "price": 150,
    "currency": 'USD',
    'website': "https://www.infintor.com",
    'demo': [],
    'images': ['static/description/banner.png'],
    'depends': [
        'base',
        'product',
        'stock',
        'point_of_sale',
        'pos_restaurant',
        'website_sale',
        'website_sale_wishlist',
        # Kept only so historic sale.order app orders (and their custom fields) stay readable.
        'sale_management',
        'delivery',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/pos_config_data.xml',
        'data/mail_template_data.xml',
        'views/views.xml',
        'views/pos_order_views.xml',
        'views/res_config_settings_views.xml',
        'views/otp_signup_templates_email.xml',
        'store_front_views/banner_views.xml',
        'store_front_views/deal_views.xml',
        'brand_views/brand_views.xml',
    ],
    'assets': {
        'point_of_sale._assets_pos': [
            'restaurant_food_ordering_pos_app/static/src/pos/**/*',
        ],
    },
    'installable': True,
    'application': True,
    'web_icon': 'restaurant_food_ordering_pos_app,static/description/icon.png',
}
