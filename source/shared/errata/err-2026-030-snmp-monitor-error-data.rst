:orphan:

.. only:: (mwagent) and errata_preview

   .. _err-2026-030-snmp-monitor-error-data:

   ERR-2026-030: SNMP polling errors may expose unintended data in monitoring events
   =================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When a polled device answers with a certain kind of error report, the SNMP
   Monitor reads its error information from the wrong place and can include a
   few bytes of unrelated process memory in the generated event.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Responses from a monitored system can cause unintended process data to
   appear in generated monitoring error events and may affect service
   reliability. Access to the configured event output is required to observe
   the data.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if an SNMP Monitor service polls devices that you do not
   fully control.

   Workarounds
   -----------

   Temporarily disable SNMP Monitor services polling untrusted systems,
   restrict access to generated monitoring events, and install a corrected
   build when available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
