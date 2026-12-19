:orphan:

.. only:: (mwagent or rsyslog) and errata_preview

   .. _err-2026-052-filemonitor-regex-separator-checkpoint:

   ERR-2026-052: File Monitor may skip records when regular-expression message separators are used
   ===============================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the File Monitor splits messages with a regular-expression message
   separator, the saved read position can point past records that were not yet
   read. This is most likely with UTF-8 files that contain multibyte
   characters, with UTF-16 files, and with very large files.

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

   Unread records can be missing from the collected output, also after
   monitoring resumes. This affects the completeness of operational and audit
   logs.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a File Monitor service uses at least one
   regular-expression message separator. Compare collected records with the
   original monitored files to check for gaps.

   Workarounds
   -----------

   Where equivalent parsing is possible, use literal message separators instead
   of regular-expression separators. Keep the original monitored files and
   check collection completeness independently. After a corrected build is
   installed, missing records can be collected again by a controlled replay;
   such a replay can produce duplicate records.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 19, 2026:** Draft prepared for review; not published.
