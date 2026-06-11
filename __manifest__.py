{
    'name': 'Website Checkout checklist',
    'application': True,
    'version' : '1.0',
    'depends': ['base','website','website_sale'],
    'installable': True,
    'data': [
        # 'views/shop_cart_checklist.xml',
        'views/website_sale_template.xml',

    ],
    'assets': {
                'web.assets_frontend':[
                    'website_checkout_checklist/static/src/js/cart_checkout.js',
                ],
    }
}