# ReVeal Stage 1 Candidates — Batch 01/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_18_8821
- **IDs**: `reveal:train:18` -> `reveal:train:8821` | **func**: `voutf` | **project**: `debian` | **sim**: 0.9951 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:18
+++ reveal:train:8821
@@ -17,11 +17,11 @@
  }
  if ( 0 == cut ) cut = width - 1 ;
  ( void ) fwrite ( ptr , cut + 1 , 1 , config -> errors ) ;
  fputs ( "\n" , config -> errors ) ;
  ptr += cut + 1 ;
- len -= cut ;
+ len -= cut + 1 ;
  }
  else {
  fputs ( ptr , config -> errors ) ;
  len = 0 ;
  }
```

## reveal_clean_28_15745
- **IDs**: `reveal:train:28` -> `reveal:train:15745` | **func**: `parse_arg` | **project**: `debian` | **sim**: 0.9905 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:28
+++ reveal:train:15745
@@ -1,8 +1,9 @@
 static gint parse_arg ( tvbuff_t * tvb , packet_info * pinfo , proto_item * header_item , guint encoding , gint offset , proto_tree * field_tree , gboolean is_reply_to , guint8 type_id , guint8 field_code , guint8 * * signature , guint8 * signature_length , gint field_starting_offset ) {
  gint length ;
  gint padding_start ;
+ gint saved_offset = offset ;
  const gchar * header_type_name = NULL ;
  switch ( type_id ) {
  case ARG_INVALID : header_type_name = "invalid" ;
  offset = round_to_8byte ( offset + 1 , field_starting_offset ) ;
  break ;
@@ -260,7 +261,11 @@
  proto_item_append_text ( header_item , "%s" , header_type_name ) ;
  }
  if ( offset > ( gint ) tvb_reported_length ( tvb ) ) {
  offset = ( gint ) tvb_reported_length ( tvb ) ;
  }
+ else if ( offset == saved_offset ) {
+ proto_tree_add_expert ( field_tree , pinfo , & ei_alljoyn_empty_arg , tvb , offset , 0 ) ;
+ offset = ( gint ) tvb_reported_length ( tvb ) ;
+ }
  return offset ;
  }
```

## reveal_clean_47_8865
- **IDs**: `reveal:train:47` -> `reveal:train:8865` | **func**: `print_mi_data` | **project**: `chrome` | **sim**: 0.988 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:47
+++ reveal:train:8865
@@ -1,9 +1,9 @@
 static void print_mi_data ( VP9_COMMON * cm , FILE * file , const char * descriptor , size_t member_offset ) {
  int mi_row , mi_col ;
  int mi_index = 0 ;
- MODE_INFO * * mi = cm -> mi_grid_visible ;
+ MODE_INFO * * mi = NULL ;
  int rows = cm -> mi_rows ;
  int cols = cm -> mi_cols ;
  char prefix = descriptor [ 0 ] ;
  log_frame_info ( cm , descriptor , file ) ;
  mi_index = 0 ;
```

## reveal_clean_52_15574
- **IDs**: `reveal:train:52` -> `reveal:train:15574` | **func**: `dca_decode_frame` | **project**: `debian` | **sim**: 0.9993 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:52
+++ reveal:train:15574
@@ -117,11 +117,11 @@
  av_log ( avctx , AV_LOG_ERROR , "Non standard configuration %d !\n" , s -> amode ) ;
  return AVERROR_INVALIDDATA ;
  }
  avctx -> channels = channels ;
  frame -> nb_samples = 256 * ( s -> sample_blocks / 8 ) ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples_flt = ( float * * ) frame -> extended_data ;
  if ( avctx -> channels < full_channels ) {
```

## reveal_clean_71_17698
- **IDs**: `reveal:train:71` -> `reveal:train:17698` | **func**: `compile_tree` | **project**: `debian` | **sim**: 0.9873 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:71
+++ reveal:train:17698
@@ -1,10 +1,10 @@
 size_t compile_tree ( struct filter_op * * fop ) {
  int i = 1 ;
  struct filter_op * array = NULL ;
  struct unfold_elm * ue ;
- BUG_IF ( tree_root == NULL ) ;
+ if ( tree_root == NULL ) return 0 ;
  fprintf ( stdout , " Unfolding the meta-tree " ) ;
  fflush ( stdout ) ;
  unfold_blk ( & tree_root ) ;
  fprintf ( stdout , " done.\n\n" ) ;
  labels_to_offsets ( ) ;
```

## reveal_clean_121_17823
- **IDs**: `reveal:train:121` -> `reveal:train:17823` | **func**: `psf_fwrite` | **project**: `debian` | **sim**: 0.9636 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:121
+++ reveal:train:17823
@@ -1,8 +1,9 @@
 sf_count_t psf_fwrite ( const void * ptr , sf_count_t bytes , sf_count_t items , SF_PRIVATE * psf ) {
  sf_count_t total = 0 ;
  ssize_t count ;
+ if ( bytes == 0 || items == 0 ) return 0 ;
  if ( psf -> virtual_io ) return psf -> vio . write ( ptr , bytes * items , psf -> vio_user_data ) / bytes ;
  items *= bytes ;
  if ( items <= 0 ) return 0 ;
  while ( items > 0 ) {
  count = ( items > SENSIBLE_SIZE ) ? SENSIBLE_SIZE : items ;
```

## reveal_clean_137_5951
- **IDs**: `reveal:train:137` -> `reveal:train:5951` | **func**: `event_process_active` | **project**: `chrome` | **sim**: 0.9945 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:137
+++ reveal:train:5951
@@ -21,9 +21,9 @@
  ev -> ev_pncalls = & ncalls ;
  while ( ncalls ) {
  ncalls -- ;
  ev -> ev_ncalls = ncalls ;
  ( * ev -> ev_callback ) ( ( int ) ev -> ev_fd , ev -> ev_res , ev -> ev_arg ) ;
- if ( base -> event_break ) return ;
+ if ( event_gotsig || base -> event_break ) return ;
  }
  }
  }
```

## reveal_clean_169_15185
- **IDs**: `reveal:train:169` -> `reveal:train:15185` | **func**: `xps_parse_path` | **project**: `debian` | **sim**: 0.9993 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:169
+++ reveal:train:15185
@@ -27,11 +27,11 @@
  char * stroke_miter_limit_att ;
  char * stroke_thickness_att ;
  char * navigate_uri_att ;
  fz_stroke_state * stroke = NULL ;
  fz_matrix transform ;
- float samples [ 32 ] ;
+ float samples [ FZ_MAX_COLORS ] ;
  fz_colorspace * colorspace ;
  fz_path * path = NULL ;
  fz_path * stroke_path = NULL ;
  fz_rect area ;
  int fill_rule ;
```

## reveal_clean_202_17694
- **IDs**: `reveal:train:202` -> `reveal:train:17694` | **func**: `parse_mb_skip` | **project**: `debian` | **sim**: 0.9976 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:202
+++ reveal:train:17694
@@ -1,9 +1,9 @@
 static void parse_mb_skip ( Wmv2Context * w ) {
  int mb_x , mb_y ;
  MpegEncContext * const s = & w -> s ;
- uint32_t * const mb_type = s -> current_picture_ptr -> f . mb_type ;
+ uint32_t * const mb_type = s -> current_picture_ptr -> mb_type ;
  w -> skip_type = get_bits ( & s -> gb , 2 ) ;
  switch ( w -> skip_type ) {
  case SKIP_TYPE_NONE : for ( mb_y = 0 ;
  mb_y < s -> mb_height ;
  mb_y ++ ) {
```

## reveal_clean_230_7810
- **IDs**: `reveal:train:230` -> `reveal:train:7810` | **func**: `_ISCIIReset` | **project**: `chrome` | **sim**: 0.996 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _ISCIIReset ( UConverter * cnv , UConverterResetChoice choice )`
- **after_sig**: `static void U_CALLCONV _ISCIIReset ( UConverter * cnv , UConverterResetChoice choice )`
```diff
--- reveal:train:230
+++ reveal:train:7810
@@ -1,6 +1,6 @@
-static void _ISCIIReset ( UConverter * cnv , UConverterResetChoice choice ) {
+static void U_CALLCONV _ISCIIReset ( UConverter * cnv , UConverterResetChoice choice ) {
  UConverterDataISCII * data = ( UConverterDataISCII * ) ( cnv -> extraInfo ) ;
  if ( choice <= UCNV_RESET_TO_UNICODE ) {
  cnv -> toUnicodeStatus = missingCharMarker ;
  cnv -> mode = 0 ;
  data -> currentDeltaToUnicode = data -> defDeltaToUnicode ;
```

## reveal_clean_259_13984
- **IDs**: `reveal:train:259` -> `reveal:train:13984` | **func**: `traverse_commit_list` | **project**: `debian` | **sim**: 0.9876 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:259
+++ reveal:train:13984
@@ -15,20 +15,20 @@
  const char * name = pending -> name ;
  const char * path = pending -> path ;
  if ( obj -> flags & ( UNINTERESTING | SEEN ) ) continue ;
  if ( obj -> type == OBJ_TAG ) {
  obj -> flags |= SEEN ;
- show_object ( obj , NULL , name , data ) ;
+ show_object ( obj , name , data ) ;
  continue ;
  }
  if ( ! path ) path = "" ;
  if ( obj -> type == OBJ_TREE ) {
- process_tree ( revs , ( struct tree * ) obj , show_object , NULL , & base , path , data ) ;
+ process_tree ( revs , ( struct tree * ) obj , show_object , & base , path , data ) ;
  continue ;
  }
  if ( obj -> type == OBJ_BLOB ) {
- process_blob ( revs , ( struct blob * ) obj , show_object , NULL , path , data ) ;
+ process_blob ( revs , ( struct blob * ) obj , show_object , & base , path , data ) ;
  continue ;
  }
  die ( "unknown pending object %s (%s)" , oid_to_hex ( & obj -> oid ) , name ) ;
  }
  object_array_clear ( & revs -> pending ) ;
```

## reveal_clean_275_14204
- **IDs**: `reveal:train:275` -> `reveal:train:14204` | **func**: `decode_frame` | **project**: `debian` | **sim**: 0.9984 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:275
+++ reveal:train:14204
@@ -33,11 +33,11 @@
  }
  src = avpkt -> data ;
  src_size = avpkt -> size ;
  }
  frame -> nb_samples = ctx -> max_frame_size ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "Me fail get_buffer()? That's unpossible!\n" ) ;
  return ret ;
  }
  samples0 = ( int16_t * ) frame -> data [ 0 ] ;
  samples1 = ( int16_t * ) frame -> data [ 1 ] ;
```

## reveal_clean_295_16808
- **IDs**: `reveal:train:295` -> `reveal:train:16808` | **func**: `rd_use_partition` | **project**: `chrome` | **sim**: 0.9977 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (code_modified)
- **before_sig**: `static void rd_use_partition ( VP9_COMP * cpi , const TileInfo * const tile , MODE_INFO * * mi_8x8 , TOKENEXTRA * * tp , int mi_row , int mi_col , BLOCK_SIZE bsize , int * rate , i`
- **after_sig**: `static void rd_use_partition ( VP9_COMP * cpi , const TileInfo * const tile , MODE_INFO * mi_8x8 , TOKENEXTRA * * tp , int mi_row , int mi_col , BLOCK_SIZE bsize , int * rate , int`
```diff
--- reveal:train:295
+++ reveal:train:16808
@@ -1,6 +1,6 @@
-static void rd_use_partition ( VP9_COMP * cpi , const TileInfo * const tile , MODE_INFO * * mi_8x8 , TOKENEXTRA * * tp , int mi_row , int mi_col , BLOCK_SIZE bsize , int * rate , int64_t * dist , int do_recon , PC_TREE * pc_tree ) {
+static void rd_use_partition ( VP9_COMP * cpi , const TileInfo * const tile , MODE_INFO * mi_8x8 , TOKENEXTRA * * tp , int mi_row , int mi_col , BLOCK_SIZE bsize , int * rate , int64_t * dist , int do_recon , PC_TREE * pc_tree ) {
  VP9_COMMON * const cm = & cpi -> common ;
  MACROBLOCK * const x = & cpi -> mb ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
  const int mis = cm -> mi_stride ;
  const int bsl = b_width_log2 ( bsize ) ;
@@ -20,11 +20,11 @@
  int chosen_rate = INT_MAX ;
  int64_t chosen_dist = INT64_MAX ;
  int64_t chosen_rd = INT64_MAX ;
  BLOCK_SIZE sub_subsize = BLOCK_4X4 ;
  int splits_below = 0 ;
- BLOCK_SIZE bs_type = mi_8x8 [ 0 ] -> mbmi . sb_type ;
+ BLOCK_SIZE bs_type = mi_8x8 [ 0 ] . src_mi -> mbmi . sb_type ;
  int do_partition_search = 1 ;
  PICK_MODE_CONTEXT * ctx = & pc_tree -> none ;
  if ( mi_row >= cm -> mi_rows || mi_col >= cm -> mi_cols ) return ;
  assert ( num_4x4_blocks_wide_lookup [ bsize ] == num_4x4_blocks_high_lookup [ bsize ] ) ;
  partition = partition_lookup [ bsl ] [ bs_type ] ;
@@ -41,11 +41,11 @@
  splits_below = 1 ;
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
  int jj = i >> 1 , ii = i & 0x01 ;
- MODE_INFO * this_mi = mi_8x8 [ jj * bss * mis + ii * bss ] ;
+ MODE_INFO * this_mi = mi_8x8 [ jj * bss * mis + ii * bss ] . src_mi ;
  if ( this_mi && this_mi -> mbmi . sb_type >= sub_subsize ) {
  splits_below = 0 ;
  }
  }
  }
@@ -56,11 +56,11 @@
  if ( none_rate < INT_MAX ) {
  none_rate += cpi -> partition_cost [ pl ] [ PARTITION_NONE ] ;
  none_rd = RDCOST ( x -> rdmult , x -> rddiv , none_rate , none_dist ) ;
  }
  restore_context ( cpi , mi_row , mi_col , a , l , sa , sl , bsize ) ;
- mi_8x8 [ 0 ] -> mbmi . sb_type = bs_type ;
+ mi_8x8 [ 0 ] . src_mi -> mbmi . sb_type = bs_type ;
  pc_tree -> partitioning = partition ;
  }
  }
  switch ( partition ) {
  case PARTITION_NONE : rd_pick_sb_modes ( cpi , tile , mi_row , mi_col , & last_part_rate , & last_part_dist , bsize , ctx , INT64_MAX , 0 ) ;
@@ -168,11 +168,11 @@
  chosen_rate += cpi -> partition_cost [ pl ] [ PARTITION_SPLIT ] ;
  chosen_rd = RDCOST ( x -> rdmult , x -> rddiv , chosen_rate , chosen_dist ) ;
  }
  }
  if ( last_part_rd < chosen_rd ) {
- mi_8x8 [ 0 ] -> mbmi . sb_type = bsize ;
+ mi_8x8 [ 0 ] . src_mi -> mbmi . sb_type = bsize ;
  if ( bsize >= BLOCK_8X8 ) pc_tree -> partitioning = partition ;
  chosen_rate = last_part_rate ;
  chosen_dist = last_part_dist ;
  chosen_rd = last_part_rd ;
  }
```

## reveal_clean_314_14772
- **IDs**: `reveal:train:314` -> `reveal:train:14772` | **func**: `_UTF16LEToUnicodeWithOffsets` | **project**: `chrome` | **sim**: 0.9996 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _UTF16LEToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _UTF16LEToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:314
+++ reveal:train:14772
@@ -1,6 +1,6 @@
-static void _UTF16LEToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _UTF16LEToUnicodeWithOffsets ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  UConverter * cnv ;
  const uint8_t * source ;
  UChar * target ;
  int32_t * offsets ;
  uint32_t targetCapacity , length , count , sourceIndex ;
```

## reveal_clean_331_11148
- **IDs**: `reveal:train:331` -> `reveal:train:11148` | **func**: `vp9_iht4x4_16_add_c` | **project**: `chrome` | **sim**: 0.9814 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_iht4x4_16_add_c ( const int16_t * input , uint8_t * dest , int stride , int tx_type )`
- **after_sig**: `void vp9_iht4x4_16_add_c ( const tran_low_t * input , uint8_t * dest , int stride , int tx_type )`
```diff
--- reveal:train:331
+++ reveal:train:11148
@@ -1,6 +1,6 @@
-void vp9_iht4x4_16_add_c ( const int16_t * input , uint8_t * dest , int stride , int tx_type ) {
+void vp9_iht4x4_16_add_c ( const tran_low_t * input , uint8_t * dest , int stride , int tx_type ) {
  const transform_2d IHT_4 [ ] = {
  {
  idct4 , idct4 }
  , {
  iadst4 , idct4 }
@@ -9,13 +9,13 @@
  , {
  iadst4 , iadst4 }
  }
  ;
  int i , j ;
- int16_t out [ 4 * 4 ] ;
- int16_t * outptr = out ;
- int16_t temp_in [ 4 ] , temp_out [ 4 ] ;
+ tran_low_t out [ 4 * 4 ] ;
+ tran_low_t * outptr = out ;
+ tran_low_t temp_in [ 4 ] , temp_out [ 4 ] ;
  for ( i = 0 ;
  i < 4 ;
  ++ i ) {
  IHT_4 [ tx_type ] . rows ( input , outptr ) ;
  input += 4 ;
```

## reveal_clean_336_12137
- **IDs**: `reveal:train:336` -> `reveal:train:12137` | **func**: `vp9_fht4x4_c` | **project**: `chrome` | **sim**: 0.9849 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `void vp9_fht4x4_c ( const int16_t * input , int16_t * output , int stride , int tx_type )`
- **after_sig**: `void vp9_fht4x4_c ( const int16_t * input , tran_low_t * output , int stride , int tx_type )`
```diff
--- reveal:train:336
+++ reveal:train:12137
@@ -1,14 +1,14 @@
-void vp9_fht4x4_c ( const int16_t * input , int16_t * output , int stride , int tx_type ) {
+void vp9_fht4x4_c ( const int16_t * input , tran_low_t * output , int stride , int tx_type ) {
  if ( tx_type == DCT_DCT ) {
  vp9_fdct4x4_c ( input , output , stride ) ;
  }
  else {
- int16_t out [ 4 * 4 ] ;
- int16_t * outptr = & out [ 0 ] ;
+ tran_low_t out [ 4 * 4 ] ;
+ tran_low_t * outptr = & out [ 0 ] ;
  int i , j ;
- int16_t temp_in [ 4 ] , temp_out [ 4 ] ;
+ tran_low_t temp_in [ 4 ] , temp_out [ 4 ] ;
  const transform_2d ht = FHT_4 [ tx_type ] ;
  for ( i = 0 ;
  i < 4 ;
  ++ i ) {
  for ( j = 0 ;
```

## reveal_clean_347_2886
- **IDs**: `reveal:train:347` -> `reveal:train:2886` | **func**: `handle_raw_login` | **project**: `debian` | **sim**: 0.9607 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:347
+++ reveal:train:2886
@@ -1,10 +1,11 @@
 static void handle_raw_login ( char * packet , int len , struct query * q , int fd , int userid ) {
  char myhash [ 16 ] ;
  if ( len < 16 ) return ;
  if ( userid < 0 || userid >= created_users ) return ;
  if ( ! users [ userid ] . active || users [ userid ] . disabled ) return ;
+ if ( ! users [ userid ] . authenticated ) return ;
  if ( users [ userid ] . last_pkt + 60 < time ( NULL ) ) return ;
  if ( debug >= 1 ) {
  fprintf ( stderr , "IN login raw, len %d, from user %d\n" , len , userid ) ;
  }
  login_calculate ( myhash , 16 , password , users [ userid ] . seed + 1 ) ;
@@ -15,7 +16,8 @@
  tempin = ( struct sockaddr_in * ) & ( q -> from ) ;
  memcpy ( & ( users [ userid ] . host ) , & ( tempin -> sin_addr ) , sizeof ( struct in_addr ) ) ;
  user_set_conn_type ( userid , CONN_RAW_UDP ) ;
  login_calculate ( myhash , 16 , password , users [ userid ] . seed - 1 ) ;
  send_raw ( fd , myhash , 16 , userid , RAW_HDR_CMD_LOGIN , q ) ;
+ users [ userid ] . authenticated_raw = 1 ;
  }
  }
```

## reveal_clean_360_15297
- **IDs**: `reveal:train:360` -> `reveal:train:15297` | **func**: `ff_h264_fill_default_ref_list` | **project**: `debian` | **sim**: 0.9665 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:360
+++ reveal:train:15297
@@ -20,11 +20,16 @@
  }
  if ( lens [ 0 ] == lens [ 1 ] && lens [ 1 ] > 1 ) {
  for ( i = 0 ;
  h -> default_ref_list [ 0 ] [ i ] . f . data [ 0 ] == h -> default_ref_list [ 1 ] [ i ] . f . data [ 0 ] && i < lens [ 0 ] ;
  i ++ ) ;
- if ( i == lens [ 0 ] ) FFSWAP ( Picture , h -> default_ref_list [ 1 ] [ 0 ] , h -> default_ref_list [ 1 ] [ 1 ] ) ;
+ if ( i == lens [ 0 ] ) {
+ Picture tmp ;
+ COPY_PICTURE ( & tmp , & h -> default_ref_list [ 1 ] [ 0 ] ) ;
+ COPY_PICTURE ( & h -> default_ref_list [ 1 ] [ 0 ] , & h -> default_ref_list [ 1 ] [ 1 ] ) ;
+ COPY_PICTURE ( & h -> default_ref_list [ 1 ] [ 1 ] , & tmp ) ;
+ }
  }
  }
  else {
  len = build_def_list ( h -> default_ref_list [ 0 ] , h -> short_ref , h -> short_ref_count , 0 , h -> picture_structure ) ;
  len += build_def_list ( h -> default_ref_list [ 0 ] + len , h -> long_ref , 16 , 1 , h -> picture_structure ) ;
```

## reveal_clean_386_18021
- **IDs**: `reveal:train:386` -> `reveal:train:18021` | **func**: `fill_vaapi_RefPicList` | **project**: `debian` | **sim**: 0.9886 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:386
+++ reveal:train:18021
@@ -1,9 +1,9 @@
 static void fill_vaapi_RefPicList ( VAPictureH264 RefPicList [ 32 ] , Picture * ref_list , unsigned int ref_count ) {
  unsigned int i , n = 0 ;
  for ( i = 0 ;
  i < ref_count ;
- i ++ ) if ( ref_list [ i ] . f . reference ) fill_vaapi_pic ( & RefPicList [ n ++ ] , & ref_list [ i ] , 0 ) ;
+ i ++ ) if ( ref_list [ i ] . reference ) fill_vaapi_pic ( & RefPicList [ n ++ ] , & ref_list [ i ] , 0 ) ;
  for ( ;
  n < 32 ;
  n ++ ) init_vaapi_pic ( & RefPicList [ n ] ) ;
  }
```

## reveal_clean_401_1098
- **IDs**: `reveal:train:401` -> `reveal:train:1098` | **func**: `get_variable_range` | **project**: `debian` | **sim**: 0.9713 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:401
+++ reveal:train:1098
@@ -2,17 +2,19 @@
  Datum tmin = 0 ;
  Datum tmax = 0 ;
  bool have_data = false ;
  int16 typLen ;
  bool typByVal ;
+ Oid opfuncoid ;
  Datum * values ;
  int nvalues ;
  int i ;
  # ifdef NOT_USED if ( get_actual_variable_range ( root , vardata , sortop , min , max ) ) return true ;
  # endif if ( ! HeapTupleIsValid ( vardata -> statsTuple ) ) {
  return false ;
  }
+ if ( ! statistic_proc_security_check ( vardata , ( opfuncoid = get_opcode ( sortop ) ) ) ) return false ;
  get_typlenbyval ( vardata -> atttype , & typLen , & typByVal ) ;
  if ( get_attstatsslot ( vardata -> statsTuple , vardata -> atttype , vardata -> atttypmod , STATISTIC_KIND_HISTOGRAM , sortop , NULL , & values , & nvalues , NULL , NULL ) ) {
  if ( nvalues > 0 ) {
  tmin = datumCopy ( values [ 0 ] , typByVal , typLen ) ;
  tmax = datumCopy ( values [ nvalues - 1 ] , typByVal , typLen ) ;
@@ -26,11 +28,11 @@
  }
  if ( get_attstatsslot ( vardata -> statsTuple , vardata -> atttype , vardata -> atttypmod , STATISTIC_KIND_MCV , InvalidOid , NULL , & values , & nvalues , NULL , NULL ) ) {
  bool tmin_is_mcv = false ;
  bool tmax_is_mcv = false ;
  FmgrInfo opproc ;
- fmgr_info ( get_opcode ( sortop ) , & opproc ) ;
+ fmgr_info ( opfuncoid , & opproc ) ;
  for ( i = 0 ;
  i < nvalues ;
  i ++ ) {
  if ( ! have_data ) {
  tmin = tmax = values [ i ] ;
```

## reveal_clean_470_2047
- **IDs**: `reveal:train:470` -> `reveal:train:2047` | **func**: `tak_decode_frame` | **project**: `debian` | **sim**: 0.9994 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:470
+++ reveal:train:2047
@@ -47,11 +47,11 @@
  }
  if ( s -> ti . ch_layout ) avctx -> channel_layout = s -> ti . ch_layout ;
  avctx -> channels = s -> ti . channels ;
  s -> nb_samples = s -> ti . last_frame_samples ? s -> ti . last_frame_samples : s -> ti . frame_samples ;
  frame -> nb_samples = s -> nb_samples ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) return ret ;
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) return ret ;
  if ( avctx -> bits_per_coded_sample <= 16 ) {
  int buf_size = av_samples_get_buffer_size ( NULL , avctx -> channels , s -> nb_samples , AV_SAMPLE_FMT_S32P , 0 ) ;
  av_fast_malloc ( & s -> decode_buffer , & s -> decode_buffer_size , buf_size ) ;
  if ( ! s -> decode_buffer ) return AVERROR ( ENOMEM ) ;
  ret = av_samples_fill_arrays ( ( uint8_t * * ) s -> decoded , NULL , s -> decode_buffer , avctx -> channels , s -> nb_samples , AV_SAMPLE_FMT_S32P , 0 ) ;
```

## reveal_clean_471_3108
- **IDs**: `reveal:train:471` -> `reveal:train:3108` | **func**: `vp9_idct32x32_add` | **project**: `chrome` | **sim**: 0.9836 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_idct32x32_add ( const int16_t * input , uint8_t * dest , int stride , int eob )`
- **after_sig**: `void vp9_idct32x32_add ( const tran_low_t * input , uint8_t * dest , int stride , int eob )`
```diff
--- reveal:train:471
+++ reveal:train:3108
@@ -1,5 +1,5 @@
-void vp9_idct32x32_add ( const int16_t * input , uint8_t * dest , int stride , int eob ) {
+void vp9_idct32x32_add ( const tran_low_t * input , uint8_t * dest , int stride , int eob ) {
  if ( eob == 1 ) vp9_idct32x32_1_add ( input , dest , stride ) ;
  else if ( eob <= 34 ) vp9_idct32x32_34_add ( input , dest , stride ) ;
  else vp9_idct32x32_1024_add ( input , dest , stride ) ;
  }
```

## reveal_clean_475_526
- **IDs**: `reveal:train:475` -> `reveal:train:526` | **func**: `ipvideo_decode_block_opcode_0xA` | **project**: `debian` | **sim**: 0.994 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0xA ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0xA ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:475
+++ reveal:train:526
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0xA ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0xA ( IpvideoContext * s , AVFrame * frame ) {
  int x , y ;
  unsigned char P [ 8 ] ;
  int flags = 0 ;
  bytestream2_get_buffer ( & s -> stream_ptr , P , 4 ) ;
  if ( P [ 0 ] <= P [ 1 ] ) {
```

## reveal_clean_485_396
- **IDs**: `reveal:train:485` -> `reveal:train:396` | **func**: `parse_content_disposition` | **project**: `debian` | **sim**: 0.9634 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:485
+++ reveal:train:396
@@ -5,11 +5,14 @@
  * filename_r = NULL ;
  if ( content_disposition == NULL ) return ;
  rfc822_parser_init ( & parser , ( const unsigned char * ) content_disposition , strlen ( content_disposition ) , NULL ) ;
  rfc822_skip_lwsp ( & parser ) ;
  str = t_str_new ( 32 ) ;
- if ( rfc822_parse_mime_token ( & parser , str ) < 0 ) return ;
+ if ( rfc822_parse_mime_token ( & parser , str ) < 0 ) {
+ rfc822_parser_deinit ( & parser ) ;
+ return ;
+ }
  rfc2231_parse ( & parser , & results ) ;
  filename2 = NULL ;
  for ( ;
  * results != NULL ;
  results += 2 ) {
@@ -20,6 +23,7 @@
  if ( strcasecmp ( results [ 0 ] , "filename*" ) == 0 ) filename2 = results [ 1 ] ;
  }
  if ( * filename_r == NULL ) {
  * filename_r = filename2 ;
  }
+ rfc822_parser_deinit ( & parser ) ;
  }
```

## reveal_clean_536_5768
- **IDs**: `reveal:train:536` -> `reveal:train:5768` | **func**: `sexp_to_sig` | **project**: `debian` | **sim**: 0.9927 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static gcry_err_code_t sexp_to_sig ( gcry_sexp_t sexp , gcry_mpi_t * * retarray , gcry_module_t * retalgo )`
- **after_sig**: `static gcry_err_code_t sexp_to_sig ( gcry_sexp_t sexp , gcry_mpi_t * * retarray , gcry_module_t * retalgo , int opaque )`
```diff
--- reveal:train:536
+++ reveal:train:5768
@@ -1,6 +1,6 @@
-static gcry_err_code_t sexp_to_sig ( gcry_sexp_t sexp , gcry_mpi_t * * retarray , gcry_module_t * retalgo ) {
+static gcry_err_code_t sexp_to_sig ( gcry_sexp_t sexp , gcry_mpi_t * * retarray , gcry_module_t * retalgo , int opaque ) {
  gcry_err_code_t err = 0 ;
  gcry_sexp_t list , l2 ;
  char * name ;
  const char * elems ;
  gcry_mpi_t * array ;
@@ -41,11 +41,11 @@
  }
  else pubkey = ( gcry_pk_spec_t * ) module -> spec ;
  elems = pubkey -> elements_sig ;
  array = gcry_calloc ( strlen ( elems ) + 1 , sizeof * array ) ;
  if ( ! array ) err = gpg_err_code_from_syserror ( ) ;
- if ( ! err ) err = sexp_elements_extract ( list , elems , array , NULL ) ;
+ if ( ! err ) err = sexp_elements_extract ( list , elems , array , NULL , opaque ) ;
  gcry_sexp_release ( l2 ) ;
  gcry_sexp_release ( list ) ;
  if ( err ) {
  ath_mutex_lock ( & pubkeys_registered_lock ) ;
  _gcry_module_release ( module ) ;
```

## reveal_clean_538_10340
- **IDs**: `reveal:train:538` -> `reveal:train:10340` | **func**: `ipvideo_decode_block_opcode_0x3` | **project**: `debian` | **sim**: 0.963 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0x3 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0x3 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:538
+++ reveal:train:10340
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0x3 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0x3 ( IpvideoContext * s , AVFrame * frame ) {
  unsigned char B ;
  int x , y ;
  if ( ! s -> is_16bpp ) {
  B = bytestream2_get_byte ( & s -> stream_ptr ) ;
  }
@@ -14,7 +14,7 @@
  else {
  x = - ( - 14 + ( ( B - 56 ) % 29 ) ) ;
  y = - ( 8 + ( ( B - 56 ) / 29 ) ) ;
  }
  av_dlog ( NULL , " motion byte = %d, (x, y) = (%d, %d)\n" , B , x , y ) ;
- return copy_from ( s , & s -> current_frame , x , y ) ;
+ return copy_from ( s , frame , frame , x , y ) ;
  }
```

## reveal_clean_554_783
- **IDs**: `reveal:train:554` -> `reveal:train:783` | **func**: `proto_tree_add_text_internal` | **project**: `debian` | **sim**: 0.8952 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:554
+++ reveal:train:783
@@ -1,9 +1,13 @@
 proto_item * proto_tree_add_text_internal ( proto_tree * tree , tvbuff_t * tvb , gint start , gint length , const char * format , ... ) {
  proto_item * pi ;
  va_list ap ;
  header_field_info * hfinfo ;
+ if ( length == - 1 ) {
+ length = 0 ;
+ }
+ tvb_ensure_bytes_exist ( tvb , start , length ) ;
  CHECK_FOR_NULL_TREE ( tree ) ;
  TRY_TO_FAKE_THIS_ITEM ( tree , hf_text_only , hfinfo ) ;
  pi = proto_tree_add_text_node ( tree , tvb , start , length ) ;
  TRY_TO_FAKE_THIS_REPR ( pi ) ;
  va_start ( ap , format ) ;
```

## reveal_clean_575_672
- **IDs**: `reveal:train:575` -> `reveal:train:672` | **func**: `uwsgi_php_request` | **project**: `debian` | **sim**: 0.9849 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:575
+++ reveal:train:672
@@ -117,10 +117,18 @@
  }
  usl = usl -> next ;
  }
  uwsgi_403 ( wsgi_req ) ;
  uwsgi_log ( "PHP security error: %s is not under an allowed docroot\n" , real_filename ) ;
+ return - 1 ;
+ }
+ else if ( uphp . docroot ) {
+ if ( ! uwsgi_starts_with ( real_filename , real_filename_len , uphp . docroot , uphp . docroot_len ) ) {
+ goto secure ;
+ }
+ uwsgi_403 ( wsgi_req ) ;
+ uwsgi_log ( "PHP security error: %s is not under the default docroot\n" , real_filename ) ;
  return - 1 ;
  }
  secure : if ( stat ( real_filename , & php_stat ) ) {
  uwsgi_404 ( wsgi_req ) ;
  return UWSGI_OK ;
```

## reveal_clean_584_5257
- **IDs**: `reveal:train:584` -> `reveal:train:5257` | **func**: `decode_i2_frame` | **project**: `debian` | **sim**: 0.9839 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int decode_i2_frame ( FourXContext * f , const uint8_t * buf , int length )`
- **after_sig**: `static int decode_i2_frame ( FourXContext * f , AVFrame * frame , const uint8_t * buf , int length )`
```diff
--- reveal:train:584
+++ reveal:train:5257
@@ -1,12 +1,12 @@
-static int decode_i2_frame ( FourXContext * f , const uint8_t * buf , int length ) {
+static int decode_i2_frame ( FourXContext * f , AVFrame * frame , const uint8_t * buf , int length ) {
  int x , y , x2 , y2 ;
  const int width = f -> avctx -> width ;
  const int height = f -> avctx -> height ;
  const int mbs = ( FFALIGN ( width , 16 ) >> 4 ) * ( FFALIGN ( height , 16 ) >> 4 ) ;
- uint16_t * dst = ( uint16_t * ) f -> current_picture -> data [ 0 ] ;
- const int stride = f -> current_picture -> linesize [ 0 ] >> 1 ;
+ uint16_t * dst = ( uint16_t * ) frame -> data [ 0 ] ;
+ const int stride = frame -> linesize [ 0 ] >> 1 ;
  GetByteContext g3 ;
  if ( length < mbs * 8 ) {
  av_log ( f -> avctx , AV_LOG_ERROR , "packet size too small\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
```

## reveal_clean_654_10917
- **IDs**: `reveal:train:654` -> `reveal:train:10917` | **func**: `cine_read_header` | **project**: `debian` | **sim**: 0.9947 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (error_check)
```diff
--- reveal:train:654
+++ reveal:train:10917
@@ -138,8 +138,11 @@
  set_metadata_int ( & st -> metadata , "crop_right" , avio_rl32 ( pb ) , 1 ) ;
  set_metadata_int ( & st -> metadata , "crop_bottom" , avio_rl32 ( pb ) , 1 ) ;
  avio_seek ( pb , offImageOffsets , SEEK_SET ) ;
  for ( i = 0 ;
  i < st -> duration ;
- i ++ ) av_add_index_entry ( st , avio_rl64 ( pb ) , i , 0 , 0 , AVINDEX_KEYFRAME ) ;
+ i ++ ) {
+ if ( avio_feof ( pb ) ) return AVERROR_INVALIDDATA ;
+ av_add_index_entry ( st , avio_rl64 ( pb ) , i , 0 , 0 , AVINDEX_KEYFRAME ) ;
+ }
  return 0 ;
  }
```

## reveal_clean_664_13127
- **IDs**: `reveal:train:664` -> `reveal:train:13127` | **func**: `parse_RANGEBOUNDARY` | **project**: `debian` | **sim**: 0.9905 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `int parse_RANGEBOUNDARY ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
- **after_sig**: `int parse_RANGEBOUNDARY ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... )`
```diff
--- reveal:train:664
+++ reveal:train:13127
@@ -1,6 +1,6 @@
-int parse_RANGEBOUNDARY ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
+int parse_RANGEBOUNDARY ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , const char * fmt , ... ) {
  guint32 ulType ;
  guint8 labelPresent ;
  proto_item * item ;
  proto_tree * tree ;
  const char * txt ;
@@ -13,11 +13,11 @@
  ulType = tvb_get_letohl ( tvb , offset ) ;
  proto_tree_add_item ( tree , hf_mswsp_rangeboundry_ultype , tvb , offset , 4 , ENC_LITTLE_ENDIAN ) ;
  proto_item_append_text ( item , ": Type 0x%08x" , ulType ) ;
  offset += 4 ;
  ZERO_STRUCT ( prval ) ;
- offset = parse_CBaseStorageVariant ( tvb , offset , tree , pad_tree , & prval , "prVal" ) ;
+ offset = parse_CBaseStorageVariant ( tvb , pinfo , offset , tree , pad_tree , & prval , "prVal" ) ;
  labelPresent = tvb_get_guint8 ( tvb , offset ) ;
  proto_tree_add_item ( tree , hf_mswsp_rangeboundry_labelpresent , tvb , offset , 1 , ENC_LITTLE_ENDIAN ) ;
  offset += 1 ;
  if ( labelPresent ) {
  guint32 ccLabel ;
```

## reveal_clean_721_1213
- **IDs**: `reveal:train:721` -> `reveal:train:1213` | **func**: `ff_mpeg4_set_direct_mv` | **project**: `debian` | **sim**: 0.9972 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:721
+++ reveal:train:1213
@@ -1,8 +1,8 @@
 int ff_mpeg4_set_direct_mv ( MpegEncContext * s , int mx , int my ) {
  const int mb_index = s -> mb_x + s -> mb_y * s -> mb_stride ;
- const int colocated_mb_type = s -> next_picture . f . mb_type [ mb_index ] ;
+ const int colocated_mb_type = s -> next_picture . mb_type [ mb_index ] ;
  uint16_t time_pp ;
  uint16_t time_pb ;
  int i ;
  if ( IS_8X8 ( colocated_mb_type ) ) {
  s -> mv_type = MV_TYPE_8X8 ;
@@ -16,11 +16,11 @@
  else if ( IS_INTERLACED ( colocated_mb_type ) ) {
  s -> mv_type = MV_TYPE_FIELD ;
  for ( i = 0 ;
  i < 2 ;
  i ++ ) {
- int field_select = s -> next_picture . f . ref_index [ 0 ] [ 4 * mb_index + 2 * i ] ;
+ int field_select = s -> next_picture . ref_index [ 0 ] [ 4 * mb_index + 2 * i ] ;
  s -> field_select [ 0 ] [ i ] = field_select ;
  s -> field_select [ 1 ] [ i ] = i ;
  if ( s -> top_field_first ) {
  time_pp = s -> pp_field_time - field_select + i ;
  time_pb = s -> pb_field_time - field_select + i ;
```

## reveal_clean_730_2126
- **IDs**: `reveal:train:730` -> `reveal:train:2126` | **func**: `cluster_all_databases` | **project**: `debian` | **sim**: 0.8983 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:730
+++ reveal:train:2126
@@ -1,20 +1,26 @@
 static void cluster_all_databases ( bool verbose , const char * maintenance_db , const char * host , const char * port , const char * username , enum trivalue prompt_password , const char * progname , bool echo , bool quiet ) {
  PGconn * conn ;
  PGresult * result ;
+ PQExpBufferData connstr ;
  int i ;
  conn = connectMaintenanceDatabase ( maintenance_db , host , port , username , prompt_password , progname ) ;
  result = executeQuery ( conn , "SELECT datname FROM pg_database WHERE datallowconn ORDER BY 1;
 " , progname , echo ) ;
  PQfinish ( conn ) ;
+ initPQExpBuffer ( & connstr ) ;
  for ( i = 0 ;
  i < PQntuples ( result ) ;
  i ++ ) {
  char * dbname = PQgetvalue ( result , i , 0 ) ;
  if ( ! quiet ) {
  printf ( _ ( "%s: clustering database \"%s\"\n" ) , progname , dbname ) ;
  fflush ( stdout ) ;
  }
- cluster_one_database ( dbname , verbose , NULL , host , port , username , prompt_password , progname , echo ) ;
+ resetPQExpBuffer ( & connstr ) ;
+ appendPQExpBuffer ( & connstr , "dbname=" ) ;
+ appendConnStrVal ( & connstr , dbname ) ;
+ cluster_one_database ( connstr . data , verbose , NULL , host , port , username , prompt_password , progname , echo ) ;
  }
+ termPQExpBuffer ( & connstr ) ;
  PQclear ( result ) ;
  }
```

## reveal_clean_738_5903
- **IDs**: `reveal:train:738` -> `reveal:train:5903` | **func**: `m_authenticate` | **project**: `debian` | **sim**: 0.9603 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:738
+++ reveal:train:5903
@@ -2,10 +2,14 @@
  struct Client * agent_p = NULL ;
  struct Client * saslserv_p = NULL ;
  if ( ! IsCapable ( source_p , CLICAP_SASL ) ) return 0 ;
  if ( strlen ( client_p -> id ) == 3 ) {
  exit_client ( client_p , client_p , client_p , "Mixing client and server protocol" ) ;
+ return 0 ;
+ }
+ if ( * parv [ 1 ] == ':' || strchr ( parv [ 1 ] , ' ' ) ) {
+ exit_client ( client_p , client_p , client_p , "Malformed AUTHENTICATE" ) ;
  return 0 ;
  }
  saslserv_p = find_named_client ( ConfigFileEntry . sasl_service ) ;
  if ( saslserv_p == NULL || ! IsService ( saslserv_p ) ) {
  sendto_one ( source_p , form_str ( ERR_SASLABORTED ) , me . name , EmptyString ( source_p -> name ) ? "*" : source_p -> name ) ;
```

## reveal_clean_749_11221
- **IDs**: `reveal:train:749` -> `reveal:train:11221` | **func**: `output_data` | **project**: `debian` | **sim**: 0.9966 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:749
+++ reveal:train:11221
@@ -13,11 +13,11 @@
  if ( ! s -> blockpos ) {
  av_log ( avctx , AV_LOG_ERROR , "No samples to output.\n" ) ;
  return AVERROR_INVALIDDATA ;
  }
  frame -> nb_samples = s -> blockpos ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  data_32 = ( int32_t * ) frame -> data [ 0 ] ;
  data_16 = ( int16_t * ) frame -> data [ 0 ] ;
```
