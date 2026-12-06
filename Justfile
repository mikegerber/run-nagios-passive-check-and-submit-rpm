#!/usr/bin/env -S just --justfile

PACKAGE_NAME := "run-nagios-passive-check-and-submit"

default: build

sources:
    spectool -g {{ PACKAGE_NAME }}.spec

verify: sources
    # Verify sources before creating the SRPM; -bs skips %prep and -ba runs it later.
    rpmbuild -bp {{ PACKAGE_NAME }}.spec --define "_sourcedir $(pwd)"

srpm: verify
    rpmbuild -bs {{ PACKAGE_NAME }}.spec --define "_sourcedir $(pwd)"

build: verify
    rpmbuild -ba {{ PACKAGE_NAME }}.spec --define "_sourcedir $(pwd)"

build-dep-fedora: build-dep-rocky-fedora

build-dep-rocky: build-dep-rocky-fedora

build-dep-rocky-fedora:
    sudo dnf build-dep -y {{ PACKAGE_NAME }}.spec
