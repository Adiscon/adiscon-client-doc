:orphan:

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-048-eventlog-v1-parameter-cleanup:

   ERR-2026-048: Event parameter cleanup may misassign later values
   ================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the Event Log Monitor V1 removes control characters from event
   parameters, a parameter that contains several control characters shifts the
   start of the following parameters.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **EventReporter:** ``26.11.0.613``, ``26.12.0.614``, and ``26.12.1.615``
   - **rsyslog Windows Agent:** ``26.11.0.357``, ``26.12.0.358``, and
     ``26.12.1.359``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Later event parameters and rendered messages may be incorrect, affecting
   audit interpretation or rules that use those values.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if the Event Log Monitor V1 has control character removal
   enabled.

   Workarounds
   -----------

   Disable control-character removal for affected Event Log Monitor V1 sources
   where operationally acceptable; preserve original events and install a
   corrected build when available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
