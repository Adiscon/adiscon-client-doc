:orphan:

.. only:: (mwagent) and errata_preview

   .. _err-2026-029-database-monitor-csv:

   ERR-2026-029: Database Monitor CSV processing may interrupt monitoring
   ======================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   In CSV message mode, the Database Monitor reserves too little space for
   values that need quoting. Text values with many quote characters can
   overflow that space.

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

   Certain database text values can stop monitoring and interrupt processing of
   other inputs in the same service.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a Database Monitor service uses the CSV message mode.

   Workarounds
   -----------

   Until a corrected build is available, use a non-CSV Database Monitor message
   mode where compatible with downstream processing, or temporarily disable
   this input while retaining source database records for later collection.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
