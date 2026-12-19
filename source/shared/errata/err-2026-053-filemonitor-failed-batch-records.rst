:orphan:

.. only:: (mwagent or rsyslog) and errata_preview

   .. _err-2026-053-filemonitor-failed-batch-records:

   ERR-2026-053: File Monitor may skip records of a batch that failed processing
   =============================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   With batch processing enabled, the File Monitor can continue reading after a
   batch whose processing failed or was rejected, instead of retrying the
   records of that batch.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **rsyslog Windows Agent:** ``26.11.0.357``, ``26.12.0.358``, and
     ``26.12.1.359``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Records of a failed batch can be missing from the collected output. This
   affects the completeness of operational and audit logs.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a File Monitor service has batch processing enabled and
   processing of its events can fail, for example because an action reports an
   error. Compare collected records with the original monitored files to check
   for gaps.

   Workarounds
   -----------

   Where operationally feasible, disable batch processing for the File Monitor
   until a corrected build is available. Keep the original monitored files and
   check collection completeness independently. After the correction, a failed
   batch is retried as a whole, so records of that batch that were already
   processed successfully can appear again; account for such duplicates in
   downstream systems.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 19, 2026:** Draft prepared for review; not published.
