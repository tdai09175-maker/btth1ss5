price = int(input('Nhập vào tổng số tiền ban đầu:'));
sale = 0;
last_price =0;
print('-----Hóa đơn thanh toán RIKKEI STORE--------');
if(price >= 500000):
    sale = (price * 10)/100;
    print('Số tiền được giảm giá là:',sale);
    last_price = price - sale ;
    print('Số tiền khách hàng phải trả là:',last_price);
else:
    sale = (price * 0)/100;
    print('Số tiền được giảm giá là:',sale);
    print('Số tiền khách hàng phải trả là:',price);