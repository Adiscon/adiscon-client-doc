:orphan:

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-025-eventlog-v1-binary-data:

   ERR-2026-025: Legacy Event Log Monitor may report incorrect binary data or interrupt collection
   ===============================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   The Event Log Monitor V1 reads the binary data section of an event from the
   wrong position. The reported binary data can therefore contain bytes that do
   not belong to the event, and some records can stop collection.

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

   Binary event output may be incorrect or contain unrelated process data;
   collection may stop unexpectedly.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if you use the Event Log Monitor V1. The issue is most
   visible when outputs include the binary event data property.

   Workarounds
   -----------

   Restrict event and imported-file writers to trusted principals. Consider
   Event Log Monitor V2 where operationally compatible. Removing binary fields
   from output reduces disclosure exposure but does not prevent the affected
   processing.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
