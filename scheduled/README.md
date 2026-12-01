# Scheduled product guidance

`v15-maintenance-release-errata.rst` is held outside the Sphinx source tree.
It is not included in the manuals while the affected distributed installers and
the first corrected shipping builds remain unconfirmed.

After those release details are verified, update the article's version and
mitigation statements, move it to `source/shared/faq/`, add its path to the
four product FAQ toctrees, and run the complete documentation validation and
product builds before publishing. Check that the relative MonitorWare Agent
links resolve to the matching HTML manual, and that the plain section names in
the PDF identify the same topics. The WinSyslog Japanese manual uses the same
WinSyslog FAQ. The shared article keeps `:orphan:` for the shared-only build.
