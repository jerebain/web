from copystatic import copy_static
from generatepage import generate_page

def main():
    destination = "/home/jeremy/web/public"
    source = "/home/jeremy/web/static"
    copy_static(source, destination)
    generate_page("/home/jeremy/web/content/index.md", "/home/jeremy/web/template.html", "/home/jeremy/web/public/index.html")


main()