:orphan:

.. only:: (mwagent or rsyslog) and errata_preview

   .. _err-2026-054-filemonitor-regex-separator-delay:

   ERR-2026-054: Certain regular-expression message separators may delay File Monitor collection
   =============================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   Certain combinations of a regular-expression message separator and monitored
   file content can make the File Monitor spend a disproportionate amount of
   time searching for the separator.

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

   Collection from the affected file can be delayed considerably. Corrected
   builds limit the search, report the affected record as an error, and retry
   it later; collection of that file then stays blocked until the expression or
   the file content is corrected.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if a File Monitor service uses regular-expression message
   separators, especially broad expressions that are not anchored. The risk is
   higher when untrusted processes or users can write to the monitored files.

   Workarounds
   -----------

   Use literal or suitably anchored separators where they still provide the
   required parsing, and restrict write access to monitored files to trusted
   producers. After upgrading, watch for File Monitor errors and adjust
   expressions that exceed the processing limit. Retrying a batch can produce
   duplicates of records that were already processed successfully.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 19, 2026:** Draft prepared for review; not published.
