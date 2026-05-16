#!/usr/bin/env python
import sys
import warnings
import os

from datetime import datetime

from financial_researcher.crew import FinancialResearcher

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """Run the financial researcher crew"""
    inputs= {
        'company':'Tesla',
        'year': '2026'
    }
    result=FinancialResearcher().crew().kickoff(inputs=inputs)
    print(result.raw)



if __name__=="__main__":
    run()