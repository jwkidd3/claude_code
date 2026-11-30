def summary(orders):
    t = 0
    for o in orders:
        t = t + o["total"]
    avg = t / len(orders)
    return "orders=%d revenue=%.2f avg=%.2f" % (len(orders), t, avg)
