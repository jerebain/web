import sys
from copystatic import copy_static
from generatepage import generate_pages_recursive

def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    destination = f"/home/jeremy/web/docs"
    source = f"/home/jeremy/web/static"
    copy_static(source, destination)
    generate_pages_recursive(f"/home/jeremy/web/content", f"/home/jeremy/web/template.html", f"/home/jeremy/web/docs", basepath)

main()