from copystatic import copy_static
from generatepage import generate_page,generate_pages_recursive

def main():
    destination = "/home/jeremy/web/public"
    source = "/home/jeremy/web/static"
    copy_static(source, destination)
    generate_pages_recursive("/home/jeremy/web/content", "/home/jeremy/web/template.html", "/home/jeremy/web/public")

main()