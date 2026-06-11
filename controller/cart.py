from odoo.addons.website_sale.controllers.cart import Cart
from odoo import http
from odoo.http import request



class CustomCart(Cart):
    @http.route(route='/shop/cart', type='http', auth='public', website=True, sitemap=False)
    def cart(self, id=None, access_token=None, revive_method='', **post):
        values = super().cart(id, access_token, revive_method, **post)
        print('post')
        # check = request.form['backend_boolean']
        return values







    # @http.route(
    #     route='/shop/cart/update',
    #     type='jsonrpc',
    #     auth='public',
    #     methods=['GET'],
    #     website=True,
    #     sitemap=False
    # )
    # def update_cart(self, line_id, quantity, product_id=None, **kwargs):
    #     values = super().update_cart(line_id, quantity, product_id, **kwargs)
    #     # test = request.form['backend_boolean']
    #     # if test == True:
    #     #     print('hahahhahaha')
    #     # else:
    #     #     print("333333333333")
    #     return values