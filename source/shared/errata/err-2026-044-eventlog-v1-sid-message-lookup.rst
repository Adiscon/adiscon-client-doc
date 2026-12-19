:orphan:

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-044-eventlog-v1-sid-message-lookup:

   ERR-2026-044: SID conversion during repeated event-message lookup may interrupt monitoring
   ==========================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the Event Log Monitor V1 converts account identifiers in event
   parameters and must search several message files to format an event, it can
   write beyond its storage for the converted names.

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

   Affected event processing can corrupt memory and interrupt monitoring when
   message lookup proceeds through multiple resources.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if the Event Log Monitor V1 has SID conversion enabled. The
   condition occurs for events whose message is not found in the first message
   file of their source.

   Workarounds
   -----------

   Disable SID conversion for affected Event Log Monitor V1 sources where
   operationally acceptable and install a corrected build when available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
