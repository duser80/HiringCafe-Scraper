#!/usr/bin/env python3
"""Entry point for the HiringCafe search scraper CLI."""

import utils.transport
import utils.session
from hiringcafe_scraper.cli import main

if __name__ == "__main__":
    main()
