from copystatic import copy_static

def main():
    destination = "/home/jeremy/web/public"
    source = "/home/jeremy/web/static"
    copy_static(source, destination)

main()