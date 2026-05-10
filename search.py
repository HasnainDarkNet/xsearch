#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import time
import webbrowser
import urllib.parse
from colorama import Fore, Style, init

init(autoreset=True)

class XSearch:

    def __init__(self):

        self.engines = {
            "1": {"name": "Google", "url": "https://www.google.com/search?q="},
            "2": {"name": "YouTube", "url": "https://www.youtube.com/results?search_query="},
            "3": {"name": "DuckDuckGo", "url": "https://duckduckgo.com/?q="},
            "4": {"name": "GitHub", "url": "https://github.com/search?q="},
            "5": {"name": "Wikipedia", "url": "https://en.wikipedia.org/w/index.php?search="},
            "6": {"name": "Reddit", "url": "https://www.reddit.com/search/?q="},
            "7": {"name": "Twitter", "url": "https://twitter.com/search?q="},
            "8": {"name": "Instagram", "url": "https://www.instagram.com/web/search/top/?q="},
            "9": {"name": "Custom URL", "url": ""}
        }

        self.current_engine = "1"

    def clear(self):
        os.system("clear" if os.name != "nt" else "cls")

    def loading(self):

        print(Fore.GREEN + "\n[+] Booting XSearch Terminal", end="")

        for _ in range(6):
            time.sleep(0.3)
            print(Fore.GREEN + ".", end="")

        print("\n")

    def banner(self):

        banner = f"""
{Fore.GREEN}

██╗  ██╗███████╗███████╗ █████╗ ██████╗  ██████╗██╗  ██╗
╚██╗██╔╝██╔════╝██╔════╝██╔══██╗██╔══██╗██╔════╝██║  ██║
 ╚███╔╝ ███████╗█████╗  ███████║██████╔╝██║     ███████║
 ██╔██╗ ╚════██║██╔══╝  ██╔══██║██╔══██╗██║     ██╔══██║
██╔╝ ██╗███████║███████╗██║  ██║██║  ██║╚██████╗██║  ██║
╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝

{Fore.RED}═══════════════════════════════════════════════════════════
{Fore.GREEN}              >>> XSEARCH TERMINAL <<<
{Fore.RED}═══════════════════════════════════════════════════════════

{Fore.GREEN}[{Fore.RED}+{Fore.GREEN}] Developer : HasnainDarkNet
{Fore.GREEN}[{Fore.RED}+{Fore.GREEN}] Tool      : XSearch Browser Tool
{Fore.GREEN}[{Fore.RED}+{Fore.GREEN}] Version   : 2.0
{Fore.GREEN}[{Fore.RED}+{Fore.GREEN}] Status    : ACTIVE

{Fore.RED}═══════════════════════════════════════════════════════════
        """

        print(banner)

    def menu(self):

        print(Fore.GREEN + "\n[ SEARCH ENGINES ]\n")

        for key, value in self.engines.items():
            print(Fore.GREEN + f" [{key}] {value['name']}")

        print(Fore.RED + " [0] Exit")

        print(
            Fore.GREEN
            + f"\n[+] Current Engine : {self.engines[self.current_engine]['name']}"
        )

    def select_engine(self):

        self.menu()

        choice = input(Fore.RED + "\n┌──(Select Engine)\n└─$ ")

        if choice == "0":
            print(Fore.RED + "\n[!] Exiting XSearch...")
            exit()

        elif choice in self.engines:

            self.current_engine = choice

            print(
                Fore.GREEN
                + f"\n[✓] Engine Changed To : {self.engines[choice]['name']}"
            )

            if choice == "9":

                custom = input(
                    Fore.RED
                    + "\n┌──(Custom URL with %s)\n└─$ "
                )

                self.engines["9"]["url"] = custom

        else:
            print(Fore.RED + "\n[!] Invalid Choice")

    def search(self, query):

        if not query.strip():
            return

        encoded = urllib.parse.quote(query)

        engine = self.engines[self.current_engine]

        if self.current_engine == "9":

            url = engine["url"].replace("%s", encoded)

            if "%s" not in engine["url"]:
                url = engine["url"] + encoded

        else:
            url = engine["url"] + encoded

        print(Fore.GREEN + f"\n[+] Searching : {query}")
        print(Fore.GREEN + f"[+] Engine    : {engine['name']}")
        print(Fore.GREEN + f"[+] Launching Browser...")

        time.sleep(1)

        webbrowser.open(url)

        print(Fore.GREEN + "[✓] Browser Opened Successfully")

    def run(self):

        self.clear()

        self.loading()

        self.banner()

        while True:

            print(Fore.RED + "\n═══════════════════════════════════════")
            print(Fore.GREEN + "[1] Search")
            print(Fore.GREEN + "[2] Change Engine")
            print(Fore.GREEN + "[3] Exit")
            print(Fore.RED + "═══════════════════════════════════════")

            choice = input(
                Fore.RED +
                "\n┌──(root@xsearch)-[~/terminal]\n└─$ "
            )

            if choice == "1":

                query = input(
                    Fore.RED +
                    "\n┌──(Enter Search Query)\n└─$ "
                )

                self.search(query)

            elif choice == "2":

                self.select_engine()

            elif choice == "3":

                print(Fore.RED + "\n[!] Shutting Down XSearch...")
                time.sleep(1)
                break

            else:

                print(Fore.RED + "\n[!] Invalid Option")


if __name__ == "__main__":

    try:
        tool = XSearch()
        tool.run()

    except KeyboardInterrupt:
        print(Fore.RED + "\n\n[!] Interrupted By User")
