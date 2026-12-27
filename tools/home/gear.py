exec(open('tm.py').read())
GE={'adjust':0,'hill':1,'leander':2,'btl':3}
def opengear(b,n,w=1280):
    g=page(b,w,1000);g.goto(B+'/?look=animated&mini=disney');g.wait_for_selector('.gm');g.wait_for_timeout(900)
    g.locator('#equipment button[aria-pressed]').nth(GE[n]).click();g.wait_for_timeout(700);return g
