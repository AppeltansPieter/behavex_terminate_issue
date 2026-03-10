"""General behave functionality."""
import os
import shutil
import datetime


def before_feature(context, feature):
    """
    Before feature set some parameters right.

    :param context: behave context.
    :param feature: behave feature.
    """
    print(f"Starting feature: {feature}")

def before_scenario(context, scenario):
    """
    Before scenario set some parameters.

    :param context:  behave context.
    :param scenario: behave scenario.
    """
    print(f"Starting scenario: {scenario}")


def after_scenario(context, scenario):
    """
    After scenario do some cleanup.

    :param context:  behave context.
    :param scenario: behave scenario.
    """
    print(f"Finished scenario: {scenario}")
