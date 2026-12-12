from pcc_web import jsBrowserAsciiLower
def main():
    from pcc_web._support import _Cell as LocalCell
    from pcc_js._support import _Cell as SharedCell
    assert LocalCell is SharedCell
    assert jsBrowserAsciiLower("ABC")=="abc"
    print("PCC_STANDARD_WHEEL_OK")
main()
