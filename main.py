from vnstock import Quote
quote = Quote(symbol='HPG', source='KBS')
print(quote.history(length='90', interval='d'))