:orphan:

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-040-eventlog-v1-directory-class-conversion:

   ERR-2026-040: Directory-class conversion can disrupt legacy event processing
   ============================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the Event Log Monitor V1 converts directory class identifiers in event
   text to names, it copies that text into fixed-size storage. Long or
   malformed values can exceed that storage.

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

   Certain event content can cause memory errors and unreliable processing of
   monitored events.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if the Event Log Monitor V1 has directory class name
   conversion enabled.

   Workarounds
   -----------

   Disable directory-class name conversion in affected Event Log Monitor V1
   instances until a corrected build is available; retain the original event
   text for investigation.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
