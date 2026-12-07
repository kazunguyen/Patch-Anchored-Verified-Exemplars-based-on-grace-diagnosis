# ReVeal Stage 1 Candidates — Batch 19/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_14562_4452
- **IDs**: `reveal:train:14562` -> `reveal:train:4452` | **func**: `fz_init_cached_color_converter` | **project**: `debian` | **sim**: 0.9828 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:14562
+++ reveal:train:4452
@@ -12,8 +12,9 @@
  }
  fz_catch ( ctx ) {
  fz_drop_color_converter ( ctx , & cached -> base ) ;
  fz_drop_hash_table ( ctx , cached -> hash ) ;
  fz_free ( ctx , cached ) ;
+ cc -> opaque = NULL ;
  fz_rethrow ( ctx ) ;
  }
  }
```

## reveal_clean_14579_17213
- **IDs**: `reveal:train:14579` -> `reveal:train:17213` | **func**: `test_show_object` | **project**: `debian` | **sim**: 0.9524 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `static void test_show_object ( struct object * object , const struct name_path * path , const char * last , void * data )`
- **after_sig**: `static void test_show_object ( struct object * object , const char * name , void * data )`
```diff
--- reveal:train:14579
+++ reveal:train:17213
@@ -1,6 +1,6 @@
-static void test_show_object ( struct object * object , const struct name_path * path , const char * last , void * data ) {
+static void test_show_object ( struct object * object , const char * name , void * data ) {
  struct bitmap_test_data * tdata = data ;
  int bitmap_pos ;
  bitmap_pos = bitmap_position ( object -> oid . hash ) ;
  if ( bitmap_pos < 0 ) die ( "Object not in bitmap: %s\n" , oid_to_hex ( & object -> oid ) ) ;
  bitmap_set ( tdata -> base , bitmap_pos ) ;
```

## reveal_clean_14586_15764
- **IDs**: `reveal:train:14586` -> `reveal:train:15764` | **func**: `vp9_fht8x8_c` | **project**: `chrome` | **sim**: 0.9841 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `void vp9_fht8x8_c ( const int16_t * input , int16_t * output , int stride , int tx_type )`
- **after_sig**: `void vp9_fht8x8_c ( const int16_t * input , tran_low_t * output , int stride , int tx_type )`
```diff
--- reveal:train:14586
+++ reveal:train:15764
@@ -1,14 +1,14 @@
-void vp9_fht8x8_c ( const int16_t * input , int16_t * output , int stride , int tx_type ) {
+void vp9_fht8x8_c ( const int16_t * input , tran_low_t * output , int stride , int tx_type ) {
  if ( tx_type == DCT_DCT ) {
  vp9_fdct8x8_c ( input , output , stride ) ;
  }
  else {
- int16_t out [ 64 ] ;
- int16_t * outptr = & out [ 0 ] ;
+ tran_low_t out [ 64 ] ;
+ tran_low_t * outptr = & out [ 0 ] ;
  int i , j ;
- int16_t temp_in [ 8 ] , temp_out [ 8 ] ;
+ tran_low_t temp_in [ 8 ] , temp_out [ 8 ] ;
  const transform_2d ht = FHT_8 [ tx_type ] ;
  for ( i = 0 ;
  i < 8 ;
  ++ i ) {
  for ( j = 0 ;
```

## reveal_clean_14644_17169
- **IDs**: `reveal:train:14644` -> `reveal:train:17169` | **func**: `rv30_loop_filter` | **project**: `debian` | **sim**: 0.9953 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:14644
+++ reveal:train:17169
@@ -6,20 +6,20 @@
  int loc_lim , cur_lim , left_lim = 0 , top_lim = 0 ;
  mb_pos = row * s -> mb_stride ;
  for ( mb_x = 0 ;
  mb_x < s -> mb_width ;
  mb_x ++ , mb_pos ++ ) {
- int mbtype = s -> current_picture_ptr -> f . mb_type [ mb_pos ] ;
+ int mbtype = s -> current_picture_ptr -> mb_type [ mb_pos ] ;
  if ( IS_INTRA ( mbtype ) || IS_SEPARATE_DC ( mbtype ) ) r -> deblock_coefs [ mb_pos ] = 0xFFFF ;
  if ( IS_INTRA ( mbtype ) ) r -> cbp_chroma [ mb_pos ] = 0xFF ;
  }
  mb_pos = row * s -> mb_stride ;
  for ( mb_x = 0 ;
  mb_x < s -> mb_width ;
  mb_x ++ , mb_pos ++ ) {
- cur_lim = rv30_loop_filt_lim [ s -> current_picture_ptr -> f . qscale_table [ mb_pos ] ] ;
- if ( mb_x ) left_lim = rv30_loop_filt_lim [ s -> current_picture_ptr -> f . qscale_table [ mb_pos - 1 ] ] ;
+ cur_lim = rv30_loop_filt_lim [ s -> current_picture_ptr -> qscale_table [ mb_pos ] ] ;
+ if ( mb_x ) left_lim = rv30_loop_filt_lim [ s -> current_picture_ptr -> qscale_table [ mb_pos - 1 ] ] ;
  for ( j = 0 ;
  j < 16 ;
  j += 4 ) {
  Y = s -> current_picture_ptr -> f . data [ 0 ] + mb_x * 16 + ( row * 16 + j ) * s -> linesize + 4 * ! mb_x ;
  for ( i = ! mb_x ;
@@ -58,12 +58,12 @@
  }
  mb_pos = row * s -> mb_stride ;
  for ( mb_x = 0 ;
  mb_x < s -> mb_width ;
  mb_x ++ , mb_pos ++ ) {
- cur_lim = rv30_loop_filt_lim [ s -> current_picture_ptr -> f . qscale_table [ mb_pos ] ] ;
- if ( row ) top_lim = rv30_loop_filt_lim [ s -> current_picture_ptr -> f . qscale_table [ mb_pos - s -> mb_stride ] ] ;
+ cur_lim = rv30_loop_filt_lim [ s -> current_picture_ptr -> qscale_table [ mb_pos ] ] ;
+ if ( row ) top_lim = rv30_loop_filt_lim [ s -> current_picture_ptr -> qscale_table [ mb_pos - s -> mb_stride ] ] ;
  for ( j = 4 * ! row ;
  j < 16 ;
  j += 4 ) {
  Y = s -> current_picture_ptr -> f . data [ 0 ] + mb_x * 16 + ( row * 16 + j ) * s -> linesize ;
  for ( i = 0 ;
```

## reveal_clean_14778_2230
- **IDs**: `reveal:train:14778` -> `reveal:train:2230` | **func**: `test_candidate_kf` | **project**: `chrome` | **sim**: 0.9921 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:14778
+++ reveal:train:2230
@@ -8,12 +8,12 @@
  double old_boost_score = 0.0 ;
  double decay_accumulator = 1.0 ;
  for ( i = 0 ;
  i < 16 ;
  ++ i ) {
- double next_iiratio = ( IIKFACTOR1 * local_next_frame . intra_error / DOUBLE_DIVIDE_CHECK ( local_next_frame . coded_error ) ) ;
- if ( next_iiratio > RMAX ) next_iiratio = RMAX ;
+ double next_iiratio = ( BOOST_FACTOR * local_next_frame . intra_error / DOUBLE_DIVIDE_CHECK ( local_next_frame . coded_error ) ) ;
+ if ( next_iiratio > KF_II_MAX ) next_iiratio = KF_II_MAX ;
  if ( local_next_frame . pcnt_inter > 0.85 ) decay_accumulator *= local_next_frame . pcnt_inter ;
  else decay_accumulator *= ( 0.85 + local_next_frame . pcnt_inter ) / 2.0 ;
  boost_score += ( decay_accumulator * next_iiratio ) ;
  if ( ( local_next_frame . pcnt_inter < 0.05 ) || ( next_iiratio < 1.5 ) || ( ( ( local_next_frame . pcnt_inter - local_next_frame . pcnt_neutral ) < 0.20 ) && ( next_iiratio < 3.0 ) ) || ( ( boost_score - old_boost_score ) < 3.0 ) || ( local_next_frame . intra_error < 200 ) ) {
  break ;
```

## reveal_clean_14819_2770
- **IDs**: `reveal:train:14819` -> `reveal:train:2770` | **func**: `vp9_twopass_postencode_update` | **project**: `chrome` | **sim**: 0.9643 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:14819
+++ reveal:train:2770
@@ -4,9 +4,10 @@
  const int bits_used = rc -> base_frame_target ;
  rc -> vbr_bits_off_target += rc -> base_frame_target - rc -> projected_frame_size ;
  twopass -> bits_left = MAX ( twopass -> bits_left - bits_used , 0 ) ;
  if ( cpi -> common . frame_type != KEY_FRAME && ! vp9_is_upper_layer_key_frame ( cpi ) ) {
  twopass -> kf_group_bits -= bits_used ;
+ twopass -> last_kfgroup_zeromotion_pct = twopass -> kf_zeromotion_pct ;
  }
  twopass -> kf_group_bits = MAX ( twopass -> kf_group_bits , 0 ) ;
  ++ twopass -> gf_group . index ;
  }
```

## reveal_clean_14909_3565
- **IDs**: `reveal:train:14909` -> `reveal:train:3565` | **func**: `dissect_usb_video_control_interface_descriptor` | **project**: `debian` | **sim**: 0.9869 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:14909
+++ reveal:train:3565
@@ -82,10 +82,14 @@
  video_conv_info = ( video_conv_info_t * ) usb_conv_info -> class_data ;
  if ( ! video_conv_info ) {
  video_conv_info = wmem_new ( wmem_file_scope ( ) , video_conv_info_t ) ;
  video_conv_info -> entities = wmem_tree_new ( wmem_file_scope ( ) ) ;
  usb_conv_info -> class_data = video_conv_info ;
+ usb_conv_info -> class_data_type = USB_CONV_VIDEO ;
+ }
+ else if ( usb_conv_info -> class_data_type != USB_CONV_VIDEO ) {
+ return descriptor_len ;
  }
  entity = ( video_entity_t * ) wmem_tree_lookup32 ( video_conv_info -> entities , entity_id ) ;
  if ( ! entity ) {
  entity = wmem_new ( wmem_file_scope ( ) , video_entity_t ) ;
  entity -> entityID = entity_id ;
```

## reveal_clean_14935_17307
- **IDs**: `reveal:train:14935` -> `reveal:train:17307` | **func**: `udev_device_info` | **project**: `chrome` | **sim**: 0.9681 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:14935
+++ reveal:train:17307
@@ -1,12 +1,12 @@
 static int udev_device_info ( struct libusb_context * ctx , int detached , struct udev_device * udev_dev , uint8_t * busnum , uint8_t * devaddr , const char * * sys_name ) {
  const char * dev_node ;
- dev_node = udev_device_get_devnode ( udev_dev ) ;
+ dev_node = device : : udev_device_get_devnode ( udev_dev ) ;
  if ( ! dev_node ) {
  return LIBUSB_ERROR_OTHER ;
  }
- * sys_name = udev_device_get_sysname ( udev_dev ) ;
+ * sys_name = device : : udev_device_get_sysname ( udev_dev ) ;
  if ( ! * sys_name ) {
  return LIBUSB_ERROR_OTHER ;
  }
  return linux_get_device_address ( ctx , detached , busnum , devaddr , dev_node , * sys_name ) ;
  }
```

## reveal_clean_14936_9526
- **IDs**: `reveal:train:14936` -> `reveal:train:9526` | **func**: `reindex_system_catalogs` | **project**: `debian` | **sim**: 0.9911 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:14936
+++ reveal:train:9526
@@ -4,11 +4,11 @@
  conn = connectDatabase ( dbname , host , port , username , prompt_password , progname , false , false ) ;
  initPQExpBuffer ( & sql ) ;
  appendPQExpBuffer ( & sql , "REINDEX" ) ;
  if ( verbose ) appendPQExpBuffer ( & sql , " (VERBOSE)" ) ;
  appendPQExpBuffer ( & sql , " SYSTEM %s;
-" , PQdb ( conn ) ) ;
+" , fmtId ( PQdb ( conn ) ) ) ;
  if ( ! executeMaintenanceCommand ( conn , sql . data , echo ) ) {
  fprintf ( stderr , _ ( "%s: reindexing of system catalogs failed: %s" ) , progname , PQerrorMessage ( conn ) ) ;
  PQfinish ( conn ) ;
  exit ( 1 ) ;
  }
```

## reveal_clean_14965_17398
- **IDs**: `reveal:train:14965` -> `reveal:train:17398` | **func**: `finit_owner` | **project**: `chrome` | **sim**: 0.8757 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:14965
+++ reveal:train:17398
@@ -8,17 +8,11 @@
  if ( result == NULL ) {
  return 0 ;
  }
  uprv_memset ( result , 0 , sizeof ( UFILE ) ) ;
  result -> fFileno = fileno ( f ) ;
- # if U_PLATFORM_USES_ONLY_WIN32_API && _MSC_VER < 1900 if ( 0 <= result -> fFileno && result -> fFileno <= 2 ) {
- # if _MSC_VER >= 1400 result -> fFile = & __iob_func ( ) [ _fileno ( f ) ] ;
- # else result -> fFile = & _iob [ _fileno ( f ) ] ;
- # endif }
- else # endif {
  result -> fFile = f ;
- }
  result -> str . fBuffer = result -> fUCBuffer ;
  result -> str . fPos = result -> fUCBuffer ;
  result -> str . fLimit = result -> fUCBuffer ;
  # if ! UCONFIG_NO_FORMATTING if ( u_locbund_init ( & result -> str . fBundle , locale ) == 0 ) {
  uprv_free ( result ) ;
```

## reveal_clean_14977_14520
- **IDs**: `reveal:train:14977` -> `reveal:train:14520` | **func**: `parse_wbxml_tag_defined` | **project**: `debian` | **sim**: 0.9941 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:14977
+++ reveal:train:14520
@@ -1,8 +1,8 @@
 static guint32 parse_wbxml_tag_defined ( proto_tree * tree , tvbuff_t * tvb , guint32 offset , guint32 str_tbl , guint8 * level , guint8 * codepage_stag , guint8 * codepage_attr , const wbxml_decoding * map ) {
  guint32 tvb_len = tvb_reported_length ( tvb ) ;
- guint32 off = offset ;
+ guint32 off = offset , last_off ;
  guint32 len ;
  guint str_len ;
  guint32 ent ;
  guint32 idx ;
  guint8 peek ;
@@ -12,10 +12,11 @@
  const char * tag_save_literal ;
  const char * tag_new_literal ;
  guint8 parsing_tag_content = FALSE ;
  tag_save_literal = NULL ;
  DebugLog ( ( "parse_wbxml_tag_defined (level = %u, offset = %u)\n" , * level , offset ) ) ;
+ last_off = off ;
  while ( off < tvb_len ) {
  peek = tvb_get_guint8 ( tvb , off ) ;
  DebugLog ( ( "STAG: (top of while) level = %3u, peek = 0x%02X, off = %u, tvb_len = %u\n" , * level , peek , off , tvb_len ) ) ;
  if ( ( peek & 0x3F ) < 4 ) switch ( peek ) {
  case 0x00 : * codepage_stag = tvb_get_guint8 ( tvb , off + 1 ) ;
@@ -198,9 +199,13 @@
  }
  }
  ( * level ) -- ;
  }
  }
+ if ( off < last_off ) {
+ THROW ( ReportedBoundsError ) ;
+ }
+ last_off = off ;
  }
  DebugLog ( ( "STAG: level = %u, Return: len = %u (end of function body)\n" , * level , off - offset ) ) ;
  return ( off - offset ) ;
  }
```

## reveal_clean_14998_10212
- **IDs**: `reveal:train:14998` -> `reveal:train:10212` | **func**: `_SCSUOpen` | **project**: `chrome` | **sim**: 0.9969 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _SCSUOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _SCSUOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:14998
+++ reveal:train:10212
@@ -1,6 +1,6 @@
-static void _SCSUOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _SCSUOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode ) {
  const char * locale = pArgs -> locale ;
  if ( pArgs -> onlyTestIsLoadable ) {
  return ;
  }
  cnv -> extraInfo = uprv_malloc ( sizeof ( SCSUData ) ) ;
```

## reveal_clean_15018_922
- **IDs**: `reveal:train:15018` -> `reveal:train:922` | **func**: `selinux_setprocattr` | **project**: `debian` | **sim**: 0.9967 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:15018
+++ reveal:train:922
@@ -12,11 +12,11 @@
  else if ( ! strcmp ( name , "keycreate" ) ) error = current_has_perm ( p , PROCESS__SETKEYCREATE ) ;
  else if ( ! strcmp ( name , "sockcreate" ) ) error = current_has_perm ( p , PROCESS__SETSOCKCREATE ) ;
  else if ( ! strcmp ( name , "current" ) ) error = current_has_perm ( p , PROCESS__SETCURRENT ) ;
  else error = - EINVAL ;
  if ( error ) return error ;
- if ( size && str [ 1 ] && str [ 1 ] != '\n' ) {
+ if ( size && str [ 0 ] && str [ 0 ] != '\n' ) {
  if ( str [ size - 1 ] == '\n' ) {
  str [ size - 1 ] = 0 ;
  size -- ;
  }
  error = security_context_to_sid ( value , size , & sid , GFP_KERNEL ) ;
```

## reveal_clean_15060_12446
- **IDs**: `reveal:train:15060` -> `reveal:train:12446` | **func**: `apply_loop_filter` | **project**: `debian` | **sim**: 0.9938 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15060
+++ reveal:train:12446
@@ -2,12 +2,12 @@
  int x , y ;
  int * bounding_values = s -> bounding_values_array + 127 ;
  int width = s -> fragment_width [ ! ! plane ] ;
  int height = s -> fragment_height [ ! ! plane ] ;
  int fragment = s -> fragment_start [ plane ] + ystart * width ;
- int stride = s -> current_frame . linesize [ plane ] ;
- uint8_t * plane_data = s -> current_frame . data [ plane ] ;
+ int stride = s -> current_frame . f -> linesize [ plane ] ;
+ uint8_t * plane_data = s -> current_frame . f -> data [ plane ] ;
  if ( ! s -> flipped_image ) stride = - stride ;
  plane_data += s -> data_offset [ plane ] + 8 * ystart * stride ;
  for ( y = ystart ;
  y < yend ;
  y ++ ) {
```

## reveal_clean_15065_16661
- **IDs**: `reveal:train:15065` -> `reveal:train:16661` | **func**: `vp9_xform_quant_dc` | **project**: `chrome` | **sim**: 0.992 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:15065
+++ reveal:train:16661
@@ -1,12 +1,12 @@
 void vp9_xform_quant_dc ( MACROBLOCK * x , int plane , int block , BLOCK_SIZE plane_bsize , TX_SIZE tx_size ) {
  MACROBLOCKD * const xd = & x -> e_mbd ;
  const struct macroblock_plane * const p = & x -> plane [ plane ] ;
  const struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
- int16_t * const coeff = BLOCK_OFFSET ( p -> coeff , block ) ;
- int16_t * const qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
- int16_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
+ tran_low_t * const coeff = BLOCK_OFFSET ( p -> coeff , block ) ;
+ tran_low_t * const qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
+ tran_low_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
  uint16_t * const eob = & p -> eobs [ block ] ;
  const int diff_stride = 4 * num_4x4_blocks_wide_lookup [ plane_bsize ] ;
  int i , j ;
  const int16_t * src_diff ;
  txfrm_block_to_raster_xy ( plane_bsize , tx_size , block , & i , & j ) ;
```

## reveal_clean_15093_3893
- **IDs**: `reveal:train:15093` -> `reveal:train:3893` | **func**: `dumpCreateDB` | **project**: `debian` | **sim**: 0.9972 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:15093
+++ reveal:train:3893
@@ -68,11 +68,11 @@
  else if ( strcmp ( dbtablespace , "pg_default" ) != 0 && ! no_tablespaces ) {
  if ( strcmp ( dbname , "postgres" ) == 0 ) appendPQExpBuffer ( buf , "\\connect template1\n" ) ;
  else appendPQExpBuffer ( buf , "\\connect postgres\n" ) ;
  appendPQExpBuffer ( buf , "ALTER DATABASE %s SET TABLESPACE %s;
 \n" , fdbname , fmtId ( dbtablespace ) ) ;
- appendPQExpBuffer ( buf , "\\connect %s\n" , fdbname ) ;
+ appendPsqlMetaConnect ( buf , dbname ) ;
  }
  if ( binary_upgrade ) {
  appendPQExpBufferStr ( buf , "-- For binary upgrade, set datfrozenxid and datminmxid.\n" ) ;
  appendPQExpBuffer ( buf , "UPDATE pg_catalog.pg_database " "SET datfrozenxid = '%u', datminmxid = '%u' " "WHERE datname = " , dbfrozenxid , dbminmxid ) ;
  appendStringLiteralConn ( buf , dbname , conn ) ;
```

## reveal_clean_15104_12110
- **IDs**: `reveal:train:15104` -> `reveal:train:12110` | **func**: `tm_adopt` | **project**: `debian` | **sim**: 0.9806 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:15104
+++ reveal:train:12110
@@ -3,10 +3,11 @@
  int status , ret ;
  pid_t sid ;
  char * env ;
  struct tcp_chan * chan = NULL ;
  sid = getsid ( pid ) ;
+ if ( ! ispidowner ( sid ) ) return ( TM_EPERM ) ;
  if ( init_done ) return TM_BADINIT ;
  init_done = 1 ;
  if ( ( tm_jobid = getenv ( "PBS_JOBID" ) ) == NULL ) tm_jobid = ( char * ) "ADOPT JOB" ;
  tm_jobid_len = strlen ( tm_jobid ) ;
  if ( ( tm_jobcookie = getenv ( "PBS_JOBCOOKIE" ) ) == NULL ) tm_jobcookie = ( char * ) "ADOPT COOKIE" ;
```

## reveal_clean_15105_18032
- **IDs**: `reveal:train:15105` -> `reveal:train:18032` | **func**: `count_segs_sb` | **project**: `chrome` | **sim**: 0.9938 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (code_modified)
- **before_sig**: `static void count_segs_sb ( const VP9_COMMON * cm , MACROBLOCKD * xd , const TileInfo * tile , MODE_INFO * * mi , int * no_pred_segcounts , int ( * temporal_predictor_count ) [ 2 ]`
- **after_sig**: `static void count_segs_sb ( const VP9_COMMON * cm , MACROBLOCKD * xd , const TileInfo * tile , MODE_INFO * mi , int * no_pred_segcounts , int ( * temporal_predictor_count ) [ 2 ] ,`
```diff
--- reveal:train:15105
+++ reveal:train:18032
@@ -1,12 +1,12 @@
-static void count_segs_sb ( const VP9_COMMON * cm , MACROBLOCKD * xd , const TileInfo * tile , MODE_INFO * * mi , int * no_pred_segcounts , int ( * temporal_predictor_count ) [ 2 ] , int * t_unpred_seg_counts , int mi_row , int mi_col , BLOCK_SIZE bsize ) {
+static void count_segs_sb ( const VP9_COMMON * cm , MACROBLOCKD * xd , const TileInfo * tile , MODE_INFO * mi , int * no_pred_segcounts , int ( * temporal_predictor_count ) [ 2 ] , int * t_unpred_seg_counts , int mi_row , int mi_col , BLOCK_SIZE bsize ) {
  const int mis = cm -> mi_stride ;
  int bw , bh ;
  const int bs = num_8x8_blocks_wide_lookup [ bsize ] , hbs = bs / 2 ;
  if ( mi_row >= cm -> mi_rows || mi_col >= cm -> mi_cols ) return ;
- bw = num_8x8_blocks_wide_lookup [ mi [ 0 ] -> mbmi . sb_type ] ;
- bh = num_8x8_blocks_high_lookup [ mi [ 0 ] -> mbmi . sb_type ] ;
+ bw = num_8x8_blocks_wide_lookup [ mi [ 0 ] . src_mi -> mbmi . sb_type ] ;
+ bh = num_8x8_blocks_high_lookup [ mi [ 0 ] . src_mi -> mbmi . sb_type ] ;
  if ( bw == bs && bh == bs ) {
  count_segs ( cm , xd , tile , mi , no_pred_segcounts , temporal_predictor_count , t_unpred_seg_counts , bs , bs , mi_row , mi_col ) ;
  }
  else if ( bw == bs && bh < bs ) {
  count_segs ( cm , xd , tile , mi , no_pred_segcounts , temporal_predictor_count , t_unpred_seg_counts , bs , hbs , mi_row , mi_col ) ;
```

## reveal_clean_15141_5709
- **IDs**: `reveal:train:15141` -> `reveal:train:5709` | **func**: `crypto_authenticate_and_decrypt` | **project**: `debian` | **sim**: 0.9517 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:15141
+++ reveal:train:5709
@@ -1,8 +1,12 @@
 int crypto_authenticate_and_decrypt ( struct crypto_instance * instance , unsigned char * buf , int * buf_len ) {
  struct crypto_config_header * cch = ( struct crypto_config_header * ) buf ;
  const char * guessed_str ;
+ if ( * buf_len <= sizeof ( struct crypto_config_header ) ) {
+ log_printf ( instance -> log_level_security , "Received message is too short... ignoring" ) ;
+ return ( - 1 ) ;
+ }
  if ( cch -> crypto_cipher_type != CRYPTO_CIPHER_TYPE_2_3 ) {
  guessed_str = NULL ;
  if ( ( cch -> crypto_cipher_type == 0xC0 && cch -> crypto_hash_type == 0x70 ) || ( cch -> crypto_cipher_type == 0x70 && cch -> crypto_hash_type == 0xC0 ) ) {
  guessed_str = "Corosync 3.x" ;
  }
```

## reveal_clean_15157_2761
- **IDs**: `reveal:train:15157` -> `reveal:train:2761` | **func**: `mv_read_header` | **project**: `debian` | **sim**: 0.9941 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (error_check)
```diff
--- reveal:train:15157
+++ reveal:train:2761
@@ -57,10 +57,11 @@
  i < vst -> nb_frames ;
  i ++ ) {
  uint32_t pos = avio_rb32 ( pb ) ;
  uint32_t asize = avio_rb32 ( pb ) ;
  uint32_t vsize = avio_rb32 ( pb ) ;
+ if ( avio_feof ( pb ) ) return AVERROR_INVALIDDATA ;
  avio_skip ( pb , 8 ) ;
  av_add_index_entry ( ast , pos , timestamp , asize , 0 , AVINDEX_KEYFRAME ) ;
  av_add_index_entry ( vst , pos + asize , i , vsize , 0 , AVINDEX_KEYFRAME ) ;
  timestamp += asize / ( ast -> codecpar -> channels * 2 ) ;
  }
```

## reveal_clean_15176_8681
- **IDs**: `reveal:train:15176` -> `reveal:train:8681` | **func**: `myisamchk` | **project**: `debian` | **sim**: 0.9979 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:15176
+++ reveal:train:8681
@@ -109,15 +109,15 @@
  Run recovery without switch 'q'" ) ;
  }
  }
  if ( ! error ) {
  if ( ( param -> testflag & ( T_REP_BY_SORT | T_REP_PARALLEL ) ) && ( mi_is_any_key_active ( share -> state . key_map ) || ( rep_quick && ! param -> keys_in_use && ! recreate ) ) && mi_test_if_sort_rep ( info , info -> state -> records , info -> s -> state . key_map , param -> force_sort ) ) {
- if ( param -> testflag & T_REP_BY_SORT ) error = mi_repair_by_sort ( param , info , filename , rep_quick ) ;
- else error = mi_repair_parallel ( param , info , filename , rep_quick ) ;
+ if ( param -> testflag & T_REP_BY_SORT ) error = mi_repair_by_sort ( param , info , filename , rep_quick , FALSE ) ;
+ else error = mi_repair_parallel ( param , info , filename , rep_quick , FALSE ) ;
  state_updated = 1 ;
  }
- else if ( param -> testflag & T_REP_ANY ) error = mi_repair ( param , info , filename , rep_quick ) ;
+ else if ( param -> testflag & T_REP_ANY ) error = mi_repair ( param , info , filename , rep_quick , FALSE ) ;
  }
  if ( ! error && param -> testflag & T_SORT_RECORDS ) {
  # ifndef TO_BE_REMOVED if ( param -> out_flag & O_NEW_DATA ) {
  ( void ) my_close ( info -> dfile , MYF ( MY_WME ) ) ;
  error |= change_to_newfile ( filename , MI_NAME_DEXT , DATA_TMP_EXT , MYF ( 0 ) ) ;
@@ -134,15 +134,15 @@
  error = mi_sort_records ( param , info , filename , param -> opt_sort_key , ( my_bool ) ! ( param -> testflag & T_REP ) , update_index ) ;
  datafile = info -> dfile ;
  if ( ! error && ! update_index ) {
  if ( param -> verbose ) puts ( "Table had a compressed index;
  We must now recreate the index" ) ;
- error = mi_repair_by_sort ( param , info , filename , 1 ) ;
- }
- }
- }
- if ( ! error && param -> testflag & T_SORT_INDEX ) error = mi_sort_index ( param , info , filename ) ;
+ error = mi_repair_by_sort ( param , info , filename , 1 , FALSE ) ;
+ }
+ }
+ }
+ if ( ! error && param -> testflag & T_SORT_INDEX ) error = mi_sort_index ( param , info , filename , FALSE ) ;
  if ( ! error ) share -> state . changed &= ~ ( STATE_CHANGED | STATE_CRASHED | STATE_CRASHED_ON_REPAIR ) ;
  else mi_mark_crashed ( info ) ;
  }
  else if ( ( param -> testflag & T_CHECK ) || ! ( param -> testflag & T_AUTO_INC ) ) {
  if ( ! ( param -> testflag & T_SILENT ) || param -> testflag & T_INFO ) printf ( "Checking MyISAM file: %s\n" , filename ) ;
```

## reveal_clean_15197_2120
- **IDs**: `reveal:train:15197` -> `reveal:train:2120` | **func**: `loop_filter_row_worker` | **project**: `chrome` | **sim**: 0.863 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (statement_removed)
- **before_sig**: `static int loop_filter_row_worker ( void * arg1 , void * arg2 )`
- **after_sig**: `static int loop_filter_row_worker ( TileWorkerData * const tile_data , void * unused )`
```diff
--- reveal:train:15197
+++ reveal:train:2120
@@ -1,7 +1,6 @@
-static int loop_filter_row_worker ( void * arg1 , void * arg2 ) {
- TileWorkerData * const tile_data = ( TileWorkerData * ) arg1 ;
+static int loop_filter_row_worker ( TileWorkerData * const tile_data , void * unused ) {
  LFWorkerData * const lf_data = & tile_data -> lfdata ;
- ( void ) arg2 ;
+ ( void ) unused ;
  loop_filter_rows_mt ( lf_data -> frame_buffer , lf_data -> cm , lf_data -> planes , lf_data -> start , lf_data -> stop , lf_data -> y_only , lf_data -> lf_sync , lf_data -> num_lf_workers ) ;
  return 1 ;
  }
```

## reveal_clean_15202_9764
- **IDs**: `reveal:train:15202` -> `reveal:train:9764` | **func**: `vout_new_buffer` | **project**: `debian` | **sim**: 0.9797 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:15202
+++ reveal:train:9764
@@ -1,10 +1,10 @@
 static picture_t * vout_new_buffer ( decoder_t * p_dec ) {
  decoder_owner_sys_t * p_owner = p_dec -> p_owner ;
  if ( p_owner -> p_vout == NULL || p_dec -> fmt_out . video . i_width != p_owner -> video . i_width || p_dec -> fmt_out . video . i_height != p_owner -> video . i_height || p_dec -> fmt_out . video . i_visible_width != p_owner -> video . i_visible_width || p_dec -> fmt_out . video . i_visible_height != p_owner -> video . i_visible_height || p_dec -> fmt_out . video . i_x_offset != p_owner -> video . i_x_offset || p_dec -> fmt_out . video . i_y_offset != p_owner -> video . i_y_offset || p_dec -> fmt_out . i_codec != p_owner -> video . i_chroma || ( int64_t ) p_dec -> fmt_out . video . i_sar_num * p_owner -> video . i_sar_den != ( int64_t ) p_dec -> fmt_out . video . i_sar_den * p_owner -> video . i_sar_num || p_dec -> fmt_out . video . orientation != p_owner -> video . orientation ) {
  vout_thread_t * p_vout ;
- if ( ! p_dec -> fmt_out . video . i_width || ! p_dec -> fmt_out . video . i_height ) {
+ if ( ! p_dec -> fmt_out . video . i_width || ! p_dec -> fmt_out . video . i_height || p_dec -> fmt_out . video . i_width < p_dec -> fmt_out . video . i_visible_width || p_dec -> fmt_out . video . i_height < p_dec -> fmt_out . video . i_visible_height ) {
  return NULL ;
  }
  video_format_t fmt = p_dec -> fmt_out . video ;
  fmt . i_chroma = p_dec -> fmt_out . i_codec ;
  p_owner -> video = fmt ;
```

## reveal_clean_15249_8397
- **IDs**: `reveal:train:15249` -> `reveal:train:8397` | **func**: `decode_element` | **project**: `debian` | **sim**: 0.9989 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:15249
+++ reveal:train:8397
@@ -19,11 +19,11 @@
  av_log ( avctx , AV_LOG_ERROR , "invalid samples per frame: %d\n" , output_samples ) ;
  return AVERROR_INVALIDDATA ;
  }
  if ( ! alac -> nb_samples ) {
  frame -> nb_samples = output_samples ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  }
  else if ( output_samples != alac -> nb_samples ) {
```

## reveal_clean_15261_1401
- **IDs**: `reveal:train:15261` -> `reveal:train:1401` | **func**: `h261_decode_mb_skipped` | **project**: `debian` | **sim**: 0.9956 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15261
+++ reveal:train:1401
@@ -14,11 +14,11 @@
  for ( j = 0 ;
  j < 6 ;
  j ++ ) s -> block_last_index [ j ] = - 1 ;
  s -> mv_dir = MV_DIR_FORWARD ;
  s -> mv_type = MV_TYPE_16X16 ;
- s -> current_picture . f . mb_type [ xy ] = MB_TYPE_SKIP | MB_TYPE_16x16 | MB_TYPE_L0 ;
+ s -> current_picture . mb_type [ xy ] = MB_TYPE_SKIP | MB_TYPE_16x16 | MB_TYPE_L0 ;
  s -> mv [ 0 ] [ 0 ] [ 0 ] = 0 ;
  s -> mv [ 0 ] [ 0 ] [ 1 ] = 0 ;
  s -> mb_skipped = 1 ;
  h -> mtype &= ~ MB_TYPE_H261_FIL ;
  ff_MPV_decode_mb ( s , s -> block ) ;
```

## reveal_clean_15263_7372
- **IDs**: `reveal:train:15263` -> `reveal:train:7372` | **func**: `vp9_init_second_pass` | **project**: `chrome` | **sim**: 0.9353 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:15263
+++ reveal:train:7372
@@ -18,14 +18,10 @@
  }
  else {
  vp9_new_framerate ( cpi , frame_rate ) ;
  twopass -> bits_left = ( int64_t ) ( stats -> duration * oxcf -> target_bandwidth / 10000000.0 ) ;
  }
- if ( ! is_two_pass_svc ) {
- twopass -> kf_intra_err_min = KF_MB_INTRA_MIN * cpi -> common . MBs ;
- twopass -> gf_intra_err_min = GF_MB_INTRA_MIN * cpi -> common . MBs ;
- }
  twopass -> sr_update_lag = 1 ;
  {
  const double avg_error = stats -> coded_error / DOUBLE_DIVIDE_CHECK ( stats -> count ) ;
  const FIRSTPASS_STATS * s = twopass -> stats_in ;
  double modified_error_total = 0.0 ;
@@ -36,6 +32,8 @@
  ++ s ;
  }
  twopass -> modified_error_left = modified_error_total ;
  }
  cpi -> rc . vbr_bits_off_target = 0 ;
+ twopass -> kf_zeromotion_pct = 100 ;
+ twopass -> last_kfgroup_zeromotion_pct = 100 ;
  }
```

## reveal_clean_15264_260
- **IDs**: `reveal:train:15264` -> `reveal:train:260` | **func**: `do_16x16_motion_iteration` | **project**: `chrome` | **sim**: 0.9946 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15264
+++ reveal:train:260
@@ -18,12 +18,12 @@
  {
  int distortion ;
  unsigned int sse ;
  cpi -> find_fractional_mv_step ( x , dst_mv , ref_mv , cpi -> common . allow_high_precision_mv , x -> errorperbit , & v_fn_ptr , 0 , mv_sf -> subpel_iters_per_step , cond_sad_list ( cpi , sad_list ) , NULL , NULL , & distortion , & sse , NULL , 0 , 0 ) ;
  }
- xd -> mi [ 0 ] -> mbmi . mode = NEWMV ;
- xd -> mi [ 0 ] -> mbmi . mv [ 0 ] . as_mv = * dst_mv ;
+ xd -> mi [ 0 ] . src_mi -> mbmi . mode = NEWMV ;
+ xd -> mi [ 0 ] . src_mi -> mbmi . mv [ 0 ] . as_mv = * dst_mv ;
  vp9_build_inter_predictors_sby ( xd , mb_row , mb_col , BLOCK_16X16 ) ;
  x -> mv_col_min = tmp_col_min ;
  x -> mv_col_max = tmp_col_max ;
  x -> mv_row_min = tmp_row_min ;
  x -> mv_row_max = tmp_row_max ;
```

## reveal_clean_15271_1369
- **IDs**: `reveal:train:15271` -> `reveal:train:1369` | **func**: `ossl_cipher_initialize` | **project**: `debian` | **sim**: 0.9456 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (statement_removed)
```diff
--- reveal:train:15271
+++ reveal:train:1369
@@ -1,19 +1,16 @@
 static VALUE ossl_cipher_initialize ( VALUE self , VALUE str ) {
  EVP_CIPHER_CTX * ctx ;
  const EVP_CIPHER * cipher ;
  char * name ;
- unsigned char dummy_key [ EVP_MAX_KEY_LENGTH ] = {
- 0 }
- ;
  name = StringValueCStr ( str ) ;
  GetCipherInit ( self , ctx ) ;
  if ( ctx ) {
  ossl_raise ( rb_eRuntimeError , "Cipher already inititalized!" ) ;
  }
  AllocCipher ( self , ctx ) ;
  if ( ! ( cipher = EVP_get_cipherbyname ( name ) ) ) {
  ossl_raise ( rb_eRuntimeError , "unsupported cipher algorithm (%" PRIsVALUE ")" , str ) ;
  }
- if ( EVP_CipherInit_ex ( ctx , cipher , NULL , dummy_key , NULL , - 1 ) != 1 ) ossl_raise ( eCipherError , NULL ) ;
+ if ( EVP_CipherInit_ex ( ctx , cipher , NULL , NULL , NULL , - 1 ) != 1 ) ossl_raise ( eCipherError , NULL ) ;
  return self ;
  }
```

## reveal_clean_15278_6939
- **IDs**: `reveal:train:15278` -> `reveal:train:6939` | **func**: `action_setRunsOnly` | **project**: `chrome` | **sim**: 0.9123 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:15278
+++ reveal:train:6939
@@ -1,4 +1,5 @@
 static UBool action_setRunsOnly ( UBiDiTransform * pTransform , UErrorCode * pErrorCode ) {
+ ( void ) pErrorCode ;
  ubidi_setReorderingMode ( pTransform -> pBidi , UBIDI_REORDER_RUNS_ONLY ) ;
  return FALSE ;
  }
```

## reveal_clean_15317_2201
- **IDs**: `reveal:train:15317` -> `reveal:train:2201` | **func**: `jpc_enc_encodemainbody` | **project**: `debian` | **sim**: 0.9987 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15317
+++ reveal:train:2201
@@ -40,11 +40,11 @@
  tileno < JAS_CAST ( int , cp -> numtiles ) ;
  ++ tileno ) {
  tilex = tileno % cp -> numhtiles ;
  tiley = tileno / cp -> numhtiles ;
  if ( ! ( enc -> curtile = jpc_enc_tile_create ( enc -> cp , enc -> image , tileno ) ) ) {
- abort ( ) ;
+ return - 1 ;
  }
  tile = enc -> curtile ;
  if ( jas_getdbglevel ( ) >= 10 ) {
  jpc_enc_dump ( enc ) ;
  }
```

## reveal_clean_15321_15857
- **IDs**: `reveal:train:15321` -> `reveal:train:15857` | **func**: `dissect_spoolss_uint16uni` | **project**: `debian` | **sim**: 0.9938 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:15321
+++ reveal:train:15857
@@ -1,10 +1,10 @@
 static int dissect_spoolss_uint16uni ( tvbuff_t * tvb , int offset , packet_info * pinfo _U_ , proto_tree * tree , guint8 * drep _U_ , char * * data , int hf_name ) {
  gint len , remaining ;
  char * text ;
  if ( offset % 2 ) offset += 2 - ( offset % 2 ) ;
- remaining = tvb_captured_length_remaining ( tvb , offset ) ;
+ remaining = tvb_reported_length_remaining ( tvb , offset ) ;
  if ( remaining <= 0 ) {
  if ( data ) * data = g_strdup ( "" ) ;
  return offset ;
  }
  text = tvb_get_string_enc ( NULL , tvb , offset , remaining , ENC_UTF_16 | ENC_LITTLE_ENDIAN ) ;
```

## reveal_clean_15326_18088
- **IDs**: `reveal:train:15326` -> `reveal:train:18088` | **func**: `main` | **project**: `debian` | **sim**: 0.9843 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:15326
+++ reveal:train:18088
@@ -57,10 +57,11 @@
  case TM_SUCCESS : break ;
  case TM_ENOTFOUND : fprintf ( stderr , "pbs_track: MOM could not find job %s\n" , JobID ) ;
  break ;
  case TM_ESYSTEM : case TM_ENOTCONNECTED : fprintf ( stderr , "pbs_track: error occurred while trying to communication with pbs_mom: %s (%d)\n" , pbse_to_txt ( rc ) , rc ) ;
  break ;
+ case TM_EPERM : fprintf ( stderr , "pbs_track: permission denied: %s (%d)\n" , pbse_to_txt ( rc ) , rc ) ;
  default : fprintf ( stderr , "pbs_track: unexpected error %s (%d) occurred\n" , pbse_to_txt ( rc ) , rc ) ;
  break ;
  }
  if ( rc != TM_SUCCESS ) {
  exit ( - 1 ) ;
```

## reveal_clean_15395_13988
- **IDs**: `reveal:train:15395` -> `reveal:train:13988` | **func**: `preview_obmc` | **project**: `debian` | **sim**: 0.9929 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15395
+++ reveal:train:13988
@@ -12,21 +12,21 @@
  i ++ ) s -> block_index [ i ] += 1 ;
  s -> mb_x ++ ;
  assert ( s -> pict_type == AV_PICTURE_TYPE_P ) ;
  do {
  if ( get_bits1 ( & s -> gb ) ) {
- mot_val = s -> current_picture . f . motion_val [ 0 ] [ s -> block_index [ 0 ] ] ;
+ mot_val = s -> current_picture . motion_val [ 0 ] [ s -> block_index [ 0 ] ] ;
  mot_val [ 0 ] = mot_val [ 2 ] = mot_val [ 0 + stride ] = mot_val [ 2 + stride ] = 0 ;
  mot_val [ 1 ] = mot_val [ 3 ] = mot_val [ 1 + stride ] = mot_val [ 3 + stride ] = 0 ;
- s -> current_picture . f . mb_type [ xy ] = MB_TYPE_SKIP | MB_TYPE_16x16 | MB_TYPE_L0 ;
+ s -> current_picture . mb_type [ xy ] = MB_TYPE_SKIP | MB_TYPE_16x16 | MB_TYPE_L0 ;
  goto end ;
  }
  cbpc = get_vlc2 ( & s -> gb , ff_h263_inter_MCBPC_vlc . table , INTER_MCBPC_VLC_BITS , 2 ) ;
  }
  while ( cbpc == 20 ) ;
  if ( cbpc & 4 ) {
- s -> current_picture . f . mb_type [ xy ] = MB_TYPE_INTRA ;
+ s -> current_picture . mb_type [ xy ] = MB_TYPE_INTRA ;
  }
  else {
  get_vlc2 ( & s -> gb , ff_h263_cbpy_vlc . table , CBPY_VLC_BITS , 1 ) ;
  if ( cbpc & 8 ) {
  if ( s -> modified_quant ) {
@@ -34,21 +34,21 @@
  else skip_bits ( & s -> gb , 5 ) ;
  }
  else skip_bits ( & s -> gb , 2 ) ;
  }
  if ( ( cbpc & 16 ) == 0 ) {
- s -> current_picture . f . mb_type [ xy ] = MB_TYPE_16x16 | MB_TYPE_L0 ;
+ s -> current_picture . mb_type [ xy ] = MB_TYPE_16x16 | MB_TYPE_L0 ;
  mot_val = ff_h263_pred_motion ( s , 0 , 0 , & pred_x , & pred_y ) ;
  if ( s -> umvplus ) mx = h263p_decode_umotion ( s , pred_x ) ;
  else mx = ff_h263_decode_motion ( s , pred_x , 1 ) ;
  if ( s -> umvplus ) my = h263p_decode_umotion ( s , pred_y ) ;
  else my = ff_h263_decode_motion ( s , pred_y , 1 ) ;
  mot_val [ 0 ] = mot_val [ 2 ] = mot_val [ 0 + stride ] = mot_val [ 2 + stride ] = mx ;
  mot_val [ 1 ] = mot_val [ 3 ] = mot_val [ 1 + stride ] = mot_val [ 3 + stride ] = my ;
  }
  else {
- s -> current_picture . f . mb_type [ xy ] = MB_TYPE_8x8 | MB_TYPE_L0 ;
+ s -> current_picture . mb_type [ xy ] = MB_TYPE_8x8 | MB_TYPE_L0 ;
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
  mot_val = ff_h263_pred_motion ( s , i , 0 , & pred_x , & pred_y ) ;
  if ( s -> umvplus ) mx = h263p_decode_umotion ( s , pred_x ) ;
```

## reveal_clean_15405_5114
- **IDs**: `reveal:train:15405` -> `reveal:train:5114` | **func**: `vp9_foreach_transformed_block_in_plane` | **project**: `chrome` | **sim**: 0.9966 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15405
+++ reveal:train:5114
@@ -1,8 +1,8 @@
 void vp9_foreach_transformed_block_in_plane ( const MACROBLOCKD * const xd , BLOCK_SIZE bsize , int plane , foreach_transformed_block_visitor visit , void * arg ) {
  const struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
- const MB_MODE_INFO * mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ const MB_MODE_INFO * mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  const TX_SIZE tx_size = plane ? get_uv_tx_size ( mbmi , pd ) : mbmi -> tx_size ;
  const BLOCK_SIZE plane_bsize = get_plane_block_size ( bsize , pd ) ;
  const int num_4x4_w = num_4x4_blocks_wide_lookup [ plane_bsize ] ;
  const int num_4x4_h = num_4x4_blocks_high_lookup [ plane_bsize ] ;
  const int step = 1 << ( tx_size << 1 ) ;
```

## reveal_clean_15443_7078
- **IDs**: `reveal:train:15443` -> `reveal:train:7078` | **func**: `init_t38_info_conv` | **project**: `debian` | **sim**: 0.9897 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (null_check)
```diff
--- reveal:train:15443
+++ reveal:train:7078
@@ -20,11 +20,10 @@
  p_conv = find_conversation ( pinfo -> fd -> num , & pinfo -> net_dst , & pinfo -> net_src , pinfo -> ptype , pinfo -> destport , pinfo -> srcport , NO_ADDR_B | NO_PORT_B ) ;
  if ( ! p_conv ) {
  p_conv = conversation_new ( pinfo -> fd -> num , & pinfo -> net_src , & pinfo -> net_dst , pinfo -> ptype , pinfo -> srcport , pinfo -> destport , NO_ADDR_B | NO_PORT_B ) ;
  conversation_set_dissector ( p_conv , t38_udp_handle ) ;
  }
- if ( ! p_t38_packet_conv ) {
  p_t38_conv = ( t38_conv * ) conversation_get_proto_data ( p_conv , proto_t38 ) ;
  if ( ! p_t38_conv ) {
  p_t38_conv = wmem_new ( wmem_file_scope ( ) , t38_conv ) ;
  p_t38_conv -> setup_method [ 0 ] = '\0' ;
  p_t38_conv -> setup_frame_number = 0 ;
@@ -46,10 +45,11 @@
  p_t38_conv -> dst_t38_info . time_first_t4_data = 0 ;
  p_t38_conv -> dst_t38_info . additional_hdlc_data_field_counter = 0 ;
  p_t38_conv -> dst_t38_info . seqnum_prev_data_field = - 1 ;
  conversation_add_proto_data ( p_conv , proto_t38 , p_t38_conv ) ;
  }
+ if ( ! p_t38_packet_conv ) {
  p_t38_packet_conv = wmem_new ( wmem_file_scope ( ) , t38_conv ) ;
  g_strlcpy ( p_t38_packet_conv -> setup_method , p_t38_conv -> setup_method , MAX_T38_SETUP_METHOD_SIZE ) ;
  p_t38_packet_conv -> setup_frame_number = p_t38_conv -> setup_frame_number ;
  memcpy ( & ( p_t38_packet_conv -> src_t38_info ) , & ( p_t38_conv -> src_t38_info ) , sizeof ( t38_conv_info ) ) ;
  memcpy ( & ( p_t38_packet_conv -> dst_t38_info ) , & ( p_t38_conv -> dst_t38_info ) , sizeof ( t38_conv_info ) ) ;
```
