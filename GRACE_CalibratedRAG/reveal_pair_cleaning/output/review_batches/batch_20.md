# ReVeal Stage 1 Candidates — Batch 20/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_15452_15799
- **IDs**: `reveal:train:15452` -> `reveal:train:15799` | **func**: `bmv_aud_decode_frame` | **project**: `debian` | **sim**: 0.9965 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:15452
+++ reveal:train:15799
@@ -10,11 +10,11 @@
  if ( buf_size < total_blocks * 65 + 1 ) {
  av_log ( avctx , AV_LOG_ERROR , "expected %d bytes, got %d\n" , total_blocks * 65 + 1 , buf_size ) ;
  return AVERROR_INVALIDDATA ;
  }
  frame -> nb_samples = total_blocks * 32 ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  output_samples = ( int16_t * ) frame -> data [ 0 ] ;
  for ( blocks = 0 ;
```

## reveal_clean_15477_17858
- **IDs**: `reveal:train:15477` -> `reveal:train:17858` | **func**: `jas_malloc` | **project**: `debian` | **sim**: 0.9787 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15477
+++ reveal:train:17858
@@ -1,7 +1,7 @@
 void * jas_malloc ( size_t size ) {
  void * result ;
- JAS_DBGLOG ( 101 , ( "jas_malloc called with %zu\n" , size ) ) ;
+ JAS_DBGLOG ( 101 , ( "jas_malloc(%zu)\n" , size ) ) ;
  result = malloc ( size ) ;
  JAS_DBGLOG ( 100 , ( "jas_malloc(%zu) -> %p\n" , size , result ) ) ;
  return result ;
  }
```

## reveal_clean_15528_2345
- **IDs**: `reveal:train:15528` -> `reveal:train:2345` | **func**: `skip_check` | **project**: `debian` | **sim**: 0.9909 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15528
+++ reveal:train:2345
@@ -11,11 +11,11 @@
  y < s -> mb_height * bw ;
  y ++ ) {
  for ( x = 0 ;
  x < s -> mb_width * bw ;
  x ++ ) {
- int off = p -> f . type == FF_BUFFER_TYPE_SHARED ? 0 : 16 ;
+ int off = p -> shared ? 0 : 16 ;
  uint8_t * dptr = p -> f . data [ plane ] + 8 * ( x + y * stride ) + off ;
  uint8_t * rptr = ref -> f . data [ plane ] + 8 * ( x + y * stride ) ;
  int v = s -> dsp . frame_skip_cmp [ 1 ] ( s , dptr , rptr , stride , 8 ) ;
  switch ( s -> avctx -> frame_skip_exp ) {
  case 0 : score = FFMAX ( score , v ) ;
```

## reveal_clean_15552_13617
- **IDs**: `reveal:train:15552` -> `reveal:train:13617` | **func**: `rds_inc_info_copy` | **project**: `debian` | **sim**: 0.979 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:15552
+++ reveal:train:13617
@@ -12,7 +12,8 @@
  minfo . laddr = saddr ;
  minfo . faddr = daddr ;
  minfo . lport = inc -> i_hdr . h_sport ;
  minfo . fport = inc -> i_hdr . h_dport ;
  }
+ minfo . flags = 0 ;
  rds_info_copy ( iter , & minfo , sizeof ( minfo ) ) ;
  }
```

## reveal_clean_15561_4219
- **IDs**: `reveal:train:15561` -> `reveal:train:4219` | **func**: `rv40_loop_filter` | **project**: `debian` | **sim**: 0.9983 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15561
+++ reveal:train:4219
@@ -13,11 +13,11 @@
  unsigned mvmasks [ 4 ] ;
  mb_pos = row * s -> mb_stride ;
  for ( mb_x = 0 ;
  mb_x < s -> mb_width ;
  mb_x ++ , mb_pos ++ ) {
- int mbtype = s -> current_picture_ptr -> f . mb_type [ mb_pos ] ;
+ int mbtype = s -> current_picture_ptr -> mb_type [ mb_pos ] ;
  if ( IS_INTRA ( mbtype ) || IS_SEPARATE_DC ( mbtype ) ) r -> cbp_luma [ mb_pos ] = r -> deblock_coefs [ mb_pos ] = 0xFFFF ;
  if ( IS_INTRA ( mbtype ) ) r -> cbp_chroma [ mb_pos ] = 0xFF ;
  }
  mb_pos = row * s -> mb_stride ;
  for ( mb_x = 0 ;
@@ -27,11 +27,11 @@
  int c_v_deblock [ 2 ] , c_h_deblock [ 2 ] ;
  int clip_left ;
  int avail [ 4 ] ;
  unsigned y_to_deblock ;
  int c_to_deblock [ 2 ] ;
- q = s -> current_picture_ptr -> f . qscale_table [ mb_pos ] ;
+ q = s -> current_picture_ptr -> qscale_table [ mb_pos ] ;
  alpha = rv40_alpha_tab [ q ] ;
  beta = rv40_beta_tab [ q ] ;
  betaY = betaC = beta * 3 ;
  if ( s -> width * s -> height <= 176 * 144 ) betaY += beta ;
  avail [ 0 ] = 1 ;
@@ -42,11 +42,11 @@
  i < 4 ;
  i ++ ) {
  if ( avail [ i ] ) {
  int pos = mb_pos + neighbour_offs_x [ i ] + neighbour_offs_y [ i ] * s -> mb_stride ;
  mvmasks [ i ] = r -> deblock_coefs [ pos ] ;
- mbtype [ i ] = s -> current_picture_ptr -> f . mb_type [ pos ] ;
+ mbtype [ i ] = s -> current_picture_ptr -> mb_type [ pos ] ;
  cbp [ i ] = r -> cbp_luma [ pos ] ;
  uvcbp [ i ] [ 0 ] = r -> cbp_chroma [ pos ] & 0xF ;
  uvcbp [ i ] [ 1 ] = r -> cbp_chroma [ pos ] >> 4 ;
  }
  else {
```

## reveal_clean_15570_607
- **IDs**: `reveal:train:15570` -> `reveal:train:607` | **func**: `cmd_network_add_modify` | **project**: `debian` | **sim**: 0.9938 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (resource_release)
```diff
--- reveal:train:15570
+++ reveal:train:607
@@ -6,12 +6,12 @@
  if ( ! cmd_get_params ( data , & free_arg , 1 | PARAM_FLAG_OPTIONS , "network add" , & optlist , & name ) ) return ;
  if ( * name == '\0' ) cmd_param_error ( CMDERR_NOT_ENOUGH_PARAMS ) ;
  rec = ircnet_find ( name ) ;
  if ( rec == NULL ) {
  if ( add == FALSE ) {
+ printformat ( NULL , NULL , MSGLEVEL_CLIENTNOTICE , IRCTXT_NETWORK_NOT_FOUND , name ) ;
  cmd_params_free ( free_arg ) ;
- printformat ( NULL , NULL , MSGLEVEL_CLIENTNOTICE , IRCTXT_NETWORK_NOT_FOUND , name ) ;
  return ;
  }
  rec = g_new0 ( IRC_CHATNET_REC , 1 ) ;
  rec -> name = g_strdup ( name ) ;
  }
```

## reveal_clean_15589_17711
- **IDs**: `reveal:train:15589` -> `reveal:train:17711` | **func**: `_warc_read` | **project**: `debian` | **sim**: 0.9446 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:15589
+++ reveal:train:17711
@@ -6,10 +6,14 @@
  eof : * buf = NULL ;
  * bsz = 0U ;
  * off = w -> cntoff + 4U ;
  w -> unconsumed = 0U ;
  return ( ARCHIVE_EOF ) ;
+ }
+ if ( w -> unconsumed ) {
+ __archive_read_consume ( a , w -> unconsumed ) ;
+ w -> unconsumed = 0U ;
  }
  rab = __archive_read_ahead ( a , 1U , & nrd ) ;
  if ( nrd < 0 ) {
  * bsz = 0U ;
  return ( int ) nrd ;
```

## reveal_clean_15599_8789
- **IDs**: `reveal:train:15599` -> `reveal:train:8789` | **func**: `vp9_print_modes_and_motion_vectors` | **project**: `chrome` | **sim**: 0.9925 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:15599
+++ reveal:train:8789
@@ -1,11 +1,11 @@
 void vp9_print_modes_and_motion_vectors ( VP9_COMMON * cm , const char * file ) {
  int mi_row ;
  int mi_col ;
  int mi_index = 0 ;
  FILE * mvs = fopen ( file , "a" ) ;
- MODE_INFO * * mi = cm -> mi_grid_visible ;
+ MODE_INFO * * mi = NULL ;
  int rows = cm -> mi_rows ;
  int cols = cm -> mi_cols ;
  print_mi_data ( cm , mvs , "Partitions:" , offsetof ( MB_MODE_INFO , sb_type ) ) ;
  print_mi_data ( cm , mvs , "Modes:" , offsetof ( MB_MODE_INFO , mode ) ) ;
  print_mi_data ( cm , mvs , "Skips:" , offsetof ( MB_MODE_INFO , skip ) ) ;
```

## reveal_clean_15612_4470
- **IDs**: `reveal:train:15612` -> `reveal:train:4470` | **func**: `vc1_decode_i_block_adv` | **project**: `debian` | **sim**: 0.998 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15612
+++ reveal:train:4470
@@ -46,13 +46,13 @@
  ac_val = s -> ac_val [ 0 ] [ 0 ] + s -> block_index [ n ] * 16 ;
  ac_val2 = ac_val ;
  scale = mquant * 2 + ( ( mquant == v -> pq ) ? v -> halfpq : 0 ) ;
  if ( dc_pred_dir ) ac_val -= 16 ;
  else ac_val -= 16 * s -> block_wrap [ n ] ;
- q1 = s -> current_picture . f . qscale_table [ mb_pos ] ;
- if ( dc_pred_dir && c_avail && mb_pos ) q2 = s -> current_picture . f . qscale_table [ mb_pos - 1 ] ;
- if ( ! dc_pred_dir && a_avail && mb_pos >= s -> mb_stride ) q2 = s -> current_picture . f . qscale_table [ mb_pos - s -> mb_stride ] ;
+ q1 = s -> current_picture . qscale_table [ mb_pos ] ;
+ if ( dc_pred_dir && c_avail && mb_pos ) q2 = s -> current_picture . qscale_table [ mb_pos - 1 ] ;
+ if ( ! dc_pred_dir && a_avail && mb_pos >= s -> mb_stride ) q2 = s -> current_picture . qscale_table [ mb_pos - s -> mb_stride ] ;
  if ( dc_pred_dir && n == 1 ) q2 = q1 ;
  if ( ! dc_pred_dir && n == 2 ) q2 = q1 ;
  if ( n == 3 ) q2 = q1 ;
  if ( coded ) {
  int last = 0 , skip , value ;
```

## reveal_clean_15626_6720
- **IDs**: `reveal:train:15626` -> `reveal:train:6720` | **func**: `vp3_init_thread_copy` | **project**: `debian` | **sim**: 0.9708 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15626
+++ reveal:train:6720
@@ -7,7 +7,7 @@
  s -> superblock_fragments = NULL ;
  s -> macroblock_coding = NULL ;
  s -> motion_val [ 0 ] = NULL ;
  s -> motion_val [ 1 ] = NULL ;
  s -> edge_emu_buffer = NULL ;
- return 0 ;
+ return init_frames ( s ) ;
  }
```

## reveal_clean_15637_5271
- **IDs**: `reveal:train:15637` -> `reveal:train:5271` | **func**: `await_reference_row` | **project**: `debian` | **sim**: 0.9898 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:15637
+++ reveal:train:5271
@@ -1,7 +1,7 @@
 static void await_reference_row ( Vp3DecodeContext * s , Vp3Fragment * fragment , int motion_y , int y ) {
- AVFrame * ref_frame ;
+ ThreadFrame * ref_frame ;
  int ref_row ;
  int border = motion_y & 1 ;
  if ( fragment -> coding_method == MODE_USING_GOLDEN || fragment -> coding_method == MODE_GOLDEN_MV ) ref_frame = & s -> golden_frame ;
  else ref_frame = & s -> last_frame ;
  ref_row = y + ( motion_y >> 1 ) ;
```

## reveal_clean_15712_1185
- **IDs**: `reveal:train:15712` -> `reveal:train:1185` | **func**: `sexp_to_enc` | **project**: `debian` | **sim**: 0.9989 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:15712
+++ reveal:train:1185
@@ -108,11 +108,11 @@
  array = gcry_calloc ( strlen ( elems ) + 1 , sizeof ( * array ) ) ;
  if ( ! array ) {
  err = gpg_err_code_from_syserror ( ) ;
  goto leave ;
  }
- err = sexp_elements_extract ( list , elems , array , NULL ) ;
+ err = sexp_elements_extract ( list , elems , array , NULL , 0 ) ;
  leave : gcry_sexp_release ( list ) ;
  gcry_sexp_release ( l2 ) ;
  gcry_free ( name ) ;
  if ( err ) {
  ath_mutex_lock ( & pubkeys_registered_lock ) ;
```

## reveal_clean_15717_5622
- **IDs**: `reveal:train:15717` -> `reveal:train:5622` | **func**: `add_range` | **project**: `debian` | **sim**: 0.9972 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15717
+++ reveal:train:5622
@@ -27,11 +27,11 @@
  assert ( tree [ current ] . low <= tree [ current ] . high ) ;
  }
  else if ( tree [ current ] . low < low && high < tree [ current ] . high ) {
  int new_high = tree [ current ] . high ;
  tree [ current ] . high = low - 1 ;
- add_range ( ctx , cmap , high + 1 , new_high , tree [ current ] . out + high + 1 - tree [ current ] . low , 0 , many ) ;
+ add_range ( ctx , cmap , high + 1 , new_high , tree [ current ] . out + high + 1 - tree [ current ] . low , 0 , tree [ current ] . many ) ;
  }
  if ( tree [ current ] . low > high ) {
  move = tree [ current ] . left ;
  gt = current ;
  }
```

## reveal_clean_15751_15748
- **IDs**: `reveal:train:15751` -> `reveal:train:15748` | **func**: `vble_restore_plane` | **project**: `debian` | **sim**: 0.9671 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static void vble_restore_plane ( VBLEContext * ctx , int plane , int offset , int width , int height )`
- **after_sig**: `static void vble_restore_plane ( VBLEContext * ctx , AVFrame * pic , int plane , int offset , int width , int height )`
```diff
--- reveal:train:15751
+++ reveal:train:15748
@@ -1,7 +1,6 @@
-static void vble_restore_plane ( VBLEContext * ctx , int plane , int offset , int width , int height ) {
- AVFrame * pic = ctx -> avctx -> coded_frame ;
+static void vble_restore_plane ( VBLEContext * ctx , AVFrame * pic , int plane , int offset , int width , int height ) {
  uint8_t * dst = pic -> data [ plane ] ;
  uint8_t * val = ctx -> val + offset ;
  int stride = pic -> linesize [ plane ] ;
  int i , j , left , left_top ;
  for ( i = 0 ;
```

## reveal_clean_15761_6457
- **IDs**: `reveal:train:15761` -> `reveal:train:6457` | **func**: `ber_get_next` | **project**: `debian` | **sim**: 0.9976 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:15761
+++ reveal:train:6457
@@ -144,8 +144,7 @@
  ber_log_printf ( LDAP_DEBUG_TRACE , ber -> ber_debug , "ber_get_next: tag 0x%lx len %ld contents:\n" , ber -> ber_tag , ber -> ber_len ) ;
  ber_log_dump ( LDAP_DEBUG_BER , ber -> ber_debug , ber , 1 ) ;
  }
  return ( ber -> ber_tag ) ;
  }
- assert ( 0 ) ;
  return LBER_DEFAULT ;
  }
```

## reveal_clean_15769_128
- **IDs**: `reveal:train:15769` -> `reveal:train:128` | **func**: `UConverter_fromUnicode_HZ_OFFSETS_LOGIC` | **project**: `chrome` | **sim**: 0.9994 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void UConverter_fromUnicode_HZ_OFFSETS_LOGIC ( UConverterFromUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV UConverter_fromUnicode_HZ_OFFSETS_LOGIC ( UConverterFromUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:15769
+++ reveal:train:128
@@ -1,6 +1,6 @@
-static void UConverter_fromUnicode_HZ_OFFSETS_LOGIC ( UConverterFromUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV UConverter_fromUnicode_HZ_OFFSETS_LOGIC ( UConverterFromUnicodeArgs * args , UErrorCode * err ) {
  const UChar * mySource = args -> source ;
  char * myTarget = args -> target ;
  int32_t * offsets = args -> offsets ;
  int32_t mySourceIndex = 0 ;
  int32_t myTargetIndex = 0 ;
```

## reveal_clean_15780_9697
- **IDs**: `reveal:train:15780` -> `reveal:train:9697` | **func**: `vp9_update_mv_count` | **project**: `chrome` | **sim**: 0.9944 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15780
+++ reveal:train:9697
@@ -1,7 +1,7 @@
 void vp9_update_mv_count ( VP9_COMMON * cm , const MACROBLOCKD * xd ) {
- const MODE_INFO * mi = xd -> mi [ 0 ] ;
+ const MODE_INFO * mi = xd -> mi [ 0 ] . src_mi ;
  const MB_MODE_INFO * const mbmi = & mi -> mbmi ;
  if ( mbmi -> sb_type < BLOCK_8X8 ) {
  const int num_4x4_w = num_4x4_blocks_wide_lookup [ mbmi -> sb_type ] ;
  const int num_4x4_h = num_4x4_blocks_high_lookup [ mbmi -> sb_type ] ;
  int idx , idy ;
```

## reveal_clean_15863_3336
- **IDs**: `reveal:train:15863` -> `reveal:train:3336` | **func**: `direct_search` | **project**: `debian` | **sim**: 0.9972 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15863
+++ reveal:train:3336
@@ -10,23 +10,23 @@
  int mx , my , xmin , xmax , ymin , ymax ;
  int16_t ( * mv_table ) [ 2 ] = s -> b_direct_mv_table ;
  c -> current_mv_penalty = c -> mv_penalty [ 1 ] + MAX_MV ;
  ymin = xmin = ( - 32 ) >> shift ;
  ymax = xmax = 31 >> shift ;
- if ( IS_8X8 ( s -> next_picture . f . mb_type [ mot_xy ] ) ) {
+ if ( IS_8X8 ( s -> next_picture . mb_type [ mot_xy ] ) ) {
  s -> mv_type = MV_TYPE_8X8 ;
  }
  else {
  s -> mv_type = MV_TYPE_16X16 ;
  }
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
  int index = s -> block_index [ i ] ;
  int min , max ;
- c -> co_located_mv [ i ] [ 0 ] = s -> next_picture . f . motion_val [ 0 ] [ index ] [ 0 ] ;
- c -> co_located_mv [ i ] [ 1 ] = s -> next_picture . f . motion_val [ 0 ] [ index ] [ 1 ] ;
+ c -> co_located_mv [ i ] [ 0 ] = s -> next_picture . motion_val [ 0 ] [ index ] [ 0 ] ;
+ c -> co_located_mv [ i ] [ 1 ] = s -> next_picture . motion_val [ 0 ] [ index ] [ 1 ] ;
  c -> direct_basis_mv [ i ] [ 0 ] = c -> co_located_mv [ i ] [ 0 ] * time_pb / time_pp + ( ( i & 1 ) << ( shift + 3 ) ) ;
  c -> direct_basis_mv [ i ] [ 1 ] = c -> co_located_mv [ i ] [ 1 ] * time_pb / time_pp + ( ( i >> 1 ) << ( shift + 3 ) ) ;
  max = FFMAX ( c -> direct_basis_mv [ i ] [ 0 ] , c -> direct_basis_mv [ i ] [ 0 ] - c -> co_located_mv [ i ] [ 0 ] ) >> shift ;
  min = FFMIN ( c -> direct_basis_mv [ i ] [ 0 ] , c -> direct_basis_mv [ i ] [ 0 ] - c -> co_located_mv [ i ] [ 0 ] ) >> shift ;
  max += 16 * mb_x + 1 ;
```

## reveal_clean_15886_7412
- **IDs**: `reveal:train:15886` -> `reveal:train:7412` | **func**: `ucnv_Latin1FromUTF8` | **project**: `chrome` | **sim**: 0.9989 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void ucnv_Latin1FromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV ucnv_Latin1FromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:15886
+++ reveal:train:7412
@@ -1,6 +1,6 @@
-static void ucnv_Latin1FromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV ucnv_Latin1FromUTF8 ( UConverterFromUnicodeArgs * pFromUArgs , UConverterToUnicodeArgs * pToUArgs , UErrorCode * pErrorCode ) {
  UConverter * utf8 ;
  const uint8_t * source , * sourceLimit ;
  uint8_t * target ;
  int32_t targetCapacity ;
  UChar32 c ;
```

## reveal_clean_15916_16544
- **IDs**: `reveal:train:15916` -> `reveal:train:16544` | **func**: `virtio_balloon_receive_stats` | **project**: `debian` | **sim**: 0.9858 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:15916
+++ reveal:train:16544
@@ -5,11 +5,11 @@
  size_t offset = 0 ;
  if ( ! virtqueue_pop ( vq , elem ) ) {
  return ;
  }
  reset_stats ( s ) ;
- while ( iov_to_buf ( elem -> out_sg , elem -> out_num , & stat , offset , sizeof ( stat ) ) == sizeof ( stat ) ) {
+ while ( iov_to_buf ( elem -> out_sg , elem -> out_num , offset , & stat , sizeof ( stat ) ) == sizeof ( stat ) ) {
  uint16_t tag = tswap16 ( stat . tag ) ;
  uint64_t val = tswap64 ( stat . val ) ;
  offset += sizeof ( stat ) ;
  if ( tag < VIRTIO_BALLOON_S_NR ) s -> stats [ tag ] = val ;
  }
```

## reveal_clean_15936_2308
- **IDs**: `reveal:train:15936` -> `reveal:train:2308` | **func**: `userauth_hostbased` | **project**: `debian` | **sim**: 0.968 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (null_check)
```diff
--- reveal:train:15936
+++ reveal:train:2308
@@ -4,14 +4,10 @@
  struct sshkey * key = NULL ;
  char * pkalg , * cuser , * chost ;
  u_char * pkblob , * sig ;
  size_t alen , blen , slen ;
  int r , pktype , authenticated = 0 ;
- if ( ! authctxt -> valid ) {
- debug2 ( "%s: disabled because of invalid user" , __func__ ) ;
- return 0 ;
- }
  if ( ( r = sshpkt_get_cstring ( ssh , & pkalg , & alen ) ) != 0 || ( r = sshpkt_get_string ( ssh , & pkblob , & blen ) ) != 0 || ( r = sshpkt_get_cstring ( ssh , & chost , NULL ) ) != 0 || ( r = sshpkt_get_cstring ( ssh , & cuser , NULL ) ) != 0 || ( r = sshpkt_get_string ( ssh , & sig , & slen ) ) != 0 ) fatal ( "%s: packet parsing: %s" , __func__ , ssh_err ( r ) ) ;
  debug ( "%s: cuser %s chost %s pkalg %s slen %zu" , __func__ , cuser , chost , pkalg , slen ) ;
  # ifdef DEBUG_PK debug ( "signature:" ) ;
  sshbuf_dump_data ( sig , siglen , stderr ) ;
  # endif pktype = sshkey_type_from_name ( pkalg ) ;
@@ -37,10 +33,14 @@
  }
  if ( match_pattern_list ( pkalg , options . hostbased_key_types , 0 ) != 1 ) {
  logit ( "%s: key type %s not in HostbasedAcceptedKeyTypes" , __func__ , sshkey_type ( key ) ) ;
  goto done ;
  }
+ if ( ! authctxt -> valid || authctxt -> user == NULL ) {
+ debug2 ( "%s: disabled because of invalid user" , __func__ ) ;
+ goto done ;
+ }
  if ( ( b = sshbuf_new ( ) ) == NULL ) fatal ( "%s: sshbuf_new failed" , __func__ ) ;
  if ( ( r = sshbuf_put_string ( b , session_id2 , session_id2_len ) ) != 0 || ( r = sshbuf_put_u8 ( b , SSH2_MSG_USERAUTH_REQUEST ) ) != 0 || ( r = sshbuf_put_cstring ( b , authctxt -> user ) ) != 0 || ( r = sshbuf_put_cstring ( b , authctxt -> service ) ) != 0 || ( r = sshbuf_put_cstring ( b , "hostbased" ) ) != 0 || ( r = sshbuf_put_string ( b , pkalg , alen ) ) != 0 || ( r = sshbuf_put_string ( b , pkblob , blen ) ) != 0 || ( r = sshbuf_put_cstring ( b , chost ) ) != 0 || ( r = sshbuf_put_cstring ( b , cuser ) ) != 0 ) fatal ( "%s: buffer error: %s" , __func__ , ssh_err ( r ) ) ;
  # ifdef DEBUG_PK sshbuf_dump ( b , stderr ) ;
  # endif auth2_record_info ( authctxt , "client user \"%.100s\", client host \"%.100s\"" , cuser , chost ) ;
  authenticated = 0 ;
```

## reveal_clean_15953_4255
- **IDs**: `reveal:train:15953` -> `reveal:train:4255` | **func**: `model_rd_for_sb_y` | **project**: `chrome` | **sim**: 0.9919 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:15953
+++ reveal:train:4255
@@ -11,15 +11,15 @@
  * sse_y = sse ;
  if ( sse < dc_quant * dc_quant >> 6 ) x -> skip_txfm [ 0 ] = 1 ;
  else if ( var < ac_quant * ac_quant >> 6 ) x -> skip_txfm [ 0 ] = 2 ;
  else x -> skip_txfm [ 0 ] = 0 ;
  if ( cpi -> common . tx_mode == TX_MODE_SELECT ) {
- if ( sse > ( var << 2 ) ) xd -> mi [ 0 ] -> mbmi . tx_size = MIN ( max_txsize_lookup [ bsize ] , tx_mode_to_biggest_tx_size [ cpi -> common . tx_mode ] ) ;
- else xd -> mi [ 0 ] -> mbmi . tx_size = TX_8X8 ;
+ if ( sse > ( var << 2 ) ) xd -> mi [ 0 ] . src_mi -> mbmi . tx_size = MIN ( max_txsize_lookup [ bsize ] , tx_mode_to_biggest_tx_size [ cpi -> common . tx_mode ] ) ;
+ else xd -> mi [ 0 ] . src_mi -> mbmi . tx_size = TX_8X8 ;
  }
  else {
- xd -> mi [ 0 ] -> mbmi . tx_size = MIN ( max_txsize_lookup [ bsize ] , tx_mode_to_biggest_tx_size [ cpi -> common . tx_mode ] ) ;
+ xd -> mi [ 0 ] . src_mi -> mbmi . tx_size = MIN ( max_txsize_lookup [ bsize ] , tx_mode_to_biggest_tx_size [ cpi -> common . tx_mode ] ) ;
  }
  vp9_model_rd_from_var_lapndz ( sse - var , 1 << num_pels_log2_lookup [ bsize ] , dc_quant >> 3 , & rate , & dist ) ;
  * out_rate_sum = rate >> 1 ;
  * out_dist_sum = dist << 3 ;
  vp9_model_rd_from_var_lapndz ( var , 1 << num_pels_log2_lookup [ bsize ] , ac_quant >> 3 , & rate , & dist ) ;
```

## reveal_clean_15969_14585
- **IDs**: `reveal:train:15969` -> `reveal:train:14585` | **func**: `u_scanf_pointer_handler` | **project**: `chrome` | **sim**: 0.9756 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:15969
+++ reveal:train:14585
@@ -1,6 +1,8 @@
 static int32_t u_scanf_pointer_handler ( UFILE * input , u_scanf_spec_info * info , ufmt_args * args , const UChar * fmt , int32_t * fmtConsumed , int32_t * argConverted ) {
+ ( void ) fmt ;
+ ( void ) fmtConsumed ;
  int32_t len ;
  int32_t skipped ;
  void * result ;
  void * * p = ( void * * ) ( args [ 0 ] . ptrValue ) ;
  skipped = u_scanf_skip_leading_ws ( input , info -> fPadChar ) ;
```

## reveal_clean_15995_10159
- **IDs**: `reveal:train:15995` -> `reveal:train:10159` | **func**: `bethsoftvid_decode_frame` | **project**: `debian` | **sim**: 0.9633 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:15995
+++ reveal:train:10159
@@ -5,11 +5,11 @@
  uint8_t * frame_end ;
  int remaining = avctx -> width ;
  int wrap_to_next_line ;
  int code , ret ;
  int yoffset ;
- if ( ( ret = avctx -> reget_buffer ( avctx , & vid -> frame ) ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , & vid -> frame ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
  return ret ;
  }
  wrap_to_next_line = vid -> frame . linesize [ 0 ] - avctx -> width ;
  if ( avpkt -> side_data_elems > 0 && avpkt -> side_data [ 0 ] . type == AV_PKT_DATA_PALETTE ) {
@@ -45,9 +45,9 @@
  if ( code < 0x80 ) bytestream2_get_buffer ( & vid -> g , dst , length ) ;
  else if ( block_type == VIDEO_I_FRAME ) memset ( dst , bytestream2_get_byte ( & vid -> g ) , length ) ;
  remaining -= length ;
  dst += length ;
  }
- end : * got_frame = 1 ;
- * ( AVFrame * ) data = vid -> frame ;
+ end : if ( ( ret = av_frame_ref ( data , & vid -> frame ) ) < 0 ) return ret ;
+ * got_frame = 1 ;
  return avpkt -> size ;
  }
```

## reveal_clean_16015_8020
- **IDs**: `reveal:train:16015` -> `reveal:train:8020` | **func**: `registerSimpleTypes` | **project**: `debian` | **sim**: 0.9959 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:16015
+++ reveal:train:8020
@@ -346,10 +346,14 @@
  static ei_register_info ei [ ] = {
  {
  & ei_array_length , {
  "opcua.array.length" , PI_UNDECODED , PI_ERROR , "Max array length exceeded" , EXPFILL }
  }
+ , {
+ & ei_nesting_depth , {
+ "opcua.nestingdepth" , PI_UNDECODED , PI_ERROR , "Max nesting depth exceeded" , EXPFILL }
+ }
  , }
  ;
  proto_register_field_array ( proto , hf , array_length ( hf ) ) ;
  proto_register_subtree_array ( ett , array_length ( ett ) ) ;
  expert_proto = expert_register_protocol ( proto ) ;
```

## reveal_clean_16027_11531
- **IDs**: `reveal:train:16027` -> `reveal:train:11531` | **func**: `kvm_put_msrs` | **project**: `debian` | **sim**: 0.9943 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:16027
+++ reveal:train:11531
@@ -34,10 +34,13 @@
  if ( has_msr_xss ) {
  kvm_msr_entry_add ( cpu , MSR_IA32_XSS , env -> xss ) ;
  }
  if ( has_msr_spec_ctrl ) {
  kvm_msr_entry_add ( cpu , MSR_IA32_SPEC_CTRL , env -> spec_ctrl ) ;
+ }
+ if ( has_msr_virt_ssbd ) {
+ kvm_msr_entry_add ( cpu , MSR_VIRT_SSBD , env -> virt_ssbd ) ;
  }
  # ifdef TARGET_X86_64 if ( lm_capable_kernel ) {
  kvm_msr_entry_add ( cpu , MSR_CSTAR , env -> cstar ) ;
  kvm_msr_entry_add ( cpu , MSR_KERNELGSBASE , env -> kernelgsbase ) ;
  kvm_msr_entry_add ( cpu , MSR_FMASK , env -> fmask ) ;
```

## reveal_clean_16037_6361
- **IDs**: `reveal:train:16037` -> `reveal:train:6361` | **func**: `decode_tag` | **project**: `debian` | **sim**: 0.995 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:16037
+++ reveal:train:6361
@@ -12,11 +12,11 @@
  }
  if ( buf_size % NELLY_BLOCK_LEN ) {
  av_log ( avctx , AV_LOG_WARNING , "Leftover bytes: %d.\n" , buf_size % NELLY_BLOCK_LEN ) ;
  }
  frame -> nb_samples = NELLY_SAMPLES * blocks ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples_flt = ( float * ) frame -> data [ 0 ] ;
  for ( i = 0 ;
```

## reveal_clean_16039_17087
- **IDs**: `reveal:train:16039` -> `reveal:train:17087` | **func**: `ipvideo_decode_block_opcode_0xC` | **project**: `debian` | **sim**: 0.9818 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0xC ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0xC ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:16039
+++ reveal:train:17087
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0xC ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0xC ( IpvideoContext * s , AVFrame * frame ) {
  int x , y ;
  for ( y = 0 ;
  y < 8 ;
  y += 2 ) {
  for ( x = 0 ;
```

## reveal_clean_16041_10138
- **IDs**: `reveal:train:16041` -> `reveal:train:10138` | **func**: `purple_logout` | **project**: `debian` | **sim**: 0.9372 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:16041
+++ reveal:train:10138
@@ -3,10 +3,13 @@
  if ( ! pd ) {
  return ;
  }
  while ( ic -> groupchats ) {
  imcb_chat_free ( ic -> groupchats -> data ) ;
+ }
+ if ( pd -> filetransfers ) {
+ purple_transfer_cancel_all ( ic ) ;
  }
  purple_account_set_enabled ( pd -> account , "BitlBee" , FALSE ) ;
  purple_connections = g_slist_remove ( purple_connections , ic ) ;
  purple_accounts_remove ( pd -> account ) ;
  imcb_chat_list_free ( ic ) ;
```

## reveal_clean_16043_11915
- **IDs**: `reveal:train:16043` -> `reveal:train:11915` | **func**: `vga_draw_line16_be` | **project**: `debian` | **sim**: 0.9138 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (call_target_changed)
- **before_sig**: `static void vga_draw_line16_be ( VGACommonState * s1 , uint8_t * d , const uint8_t * s , int width )`
- **after_sig**: `static void vga_draw_line16_be ( VGACommonState * vga , uint8_t * d , uint32_t addr , int width )`
```diff
--- reveal:train:16043
+++ reveal:train:11915
@@ -1,15 +1,15 @@
-static void vga_draw_line16_be ( VGACommonState * s1 , uint8_t * d , const uint8_t * s , int width ) {
+static void vga_draw_line16_be ( VGACommonState * vga , uint8_t * d , uint32_t addr , int width ) {
  int w ;
  uint32_t v , r , g , b ;
  w = width ;
  do {
- v = lduw_be_p ( ( void * ) s ) ;
+ v = vga_read_word_be ( vga , addr ) ;
  r = ( v >> 8 ) & 0xf8 ;
  g = ( v >> 3 ) & 0xfc ;
  b = ( v << 3 ) & 0xf8 ;
  ( ( uint32_t * ) d ) [ 0 ] = rgb_to_pixel32 ( r , g , b ) ;
- s += 2 ;
+ addr += 2 ;
  d += 4 ;
  }
  while ( -- w != 0 ) ;
  }
```

## reveal_clean_16054_14717
- **IDs**: `reveal:train:16054` -> `reveal:train:14717` | **func**: `decode_cabac_mb_skip` | **project**: `debian` | **sim**: 0.9859 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:16054
+++ reveal:train:14717
@@ -2,22 +2,22 @@
  int mba_xy , mbb_xy ;
  int ctx = 0 ;
  if ( FRAME_MBAFF ) {
  int mb_xy = mb_x + ( mb_y & ~ 1 ) * h -> mb_stride ;
  mba_xy = mb_xy - 1 ;
- if ( ( mb_y & 1 ) && h -> slice_table [ mba_xy ] == h -> slice_num && MB_FIELD == ! ! IS_INTERLACED ( h -> cur_pic . f . mb_type [ mba_xy ] ) ) mba_xy += h -> mb_stride ;
+ if ( ( mb_y & 1 ) && h -> slice_table [ mba_xy ] == h -> slice_num && MB_FIELD == ! ! IS_INTERLACED ( h -> cur_pic . mb_type [ mba_xy ] ) ) mba_xy += h -> mb_stride ;
  if ( MB_FIELD ) {
  mbb_xy = mb_xy - h -> mb_stride ;
- if ( ! ( mb_y & 1 ) && h -> slice_table [ mbb_xy ] == h -> slice_num && IS_INTERLACED ( h -> cur_pic . f . mb_type [ mbb_xy ] ) ) mbb_xy -= h -> mb_stride ;
+ if ( ! ( mb_y & 1 ) && h -> slice_table [ mbb_xy ] == h -> slice_num && IS_INTERLACED ( h -> cur_pic . mb_type [ mbb_xy ] ) ) mbb_xy -= h -> mb_stride ;
  }
  else mbb_xy = mb_x + ( mb_y - 1 ) * h -> mb_stride ;
  }
  else {
  int mb_xy = h -> mb_xy ;
  mba_xy = mb_xy - 1 ;
  mbb_xy = mb_xy - ( h -> mb_stride << FIELD_PICTURE ) ;
  }
- if ( h -> slice_table [ mba_xy ] == h -> slice_num && ! IS_SKIP ( h -> cur_pic . f . mb_type [ mba_xy ] ) ) ctx ++ ;
- if ( h -> slice_table [ mbb_xy ] == h -> slice_num && ! IS_SKIP ( h -> cur_pic . f . mb_type [ mbb_xy ] ) ) ctx ++ ;
+ if ( h -> slice_table [ mba_xy ] == h -> slice_num && ! IS_SKIP ( h -> cur_pic . mb_type [ mba_xy ] ) ) ctx ++ ;
+ if ( h -> slice_table [ mbb_xy ] == h -> slice_num && ! IS_SKIP ( h -> cur_pic . mb_type [ mbb_xy ] ) ) ctx ++ ;
  if ( h -> slice_type_nos == AV_PICTURE_TYPE_B ) ctx += 13 ;
  return get_cabac_noinline ( & h -> cabac , & h -> cabac_state [ 11 + ctx ] ) ;
  }
```

## reveal_clean_16061_17887
- **IDs**: `reveal:train:16061` -> `reveal:train:17887` | **func**: `alloc_addbyter` | **project**: `debian` | **sim**: 0.9164 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:16061
+++ reveal:train:17887
@@ -9,18 +9,19 @@
  }
  infop -> alloc = 32 ;
  infop -> len = 0 ;
  }
  else if ( infop -> len + 1 >= infop -> alloc ) {
- char * newptr ;
- newptr = realloc ( infop -> buffer , infop -> alloc * 2 ) ;
+ char * newptr = NULL ;
+ size_t newsize = infop -> alloc * 2 ;
+ if ( newsize > infop -> alloc ) newptr = realloc ( infop -> buffer , newsize ) ;
  if ( ! newptr ) {
  infop -> fail = 1 ;
  return - 1 ;
  }
  infop -> buffer = newptr ;
- infop -> alloc *= 2 ;
+ infop -> alloc = newsize ;
  }
  infop -> buffer [ infop -> len ] = outc ;
  infop -> len ++ ;
  return outc ;
  }
```

## reveal_clean_16090_18143
- **IDs**: `reveal:train:16090` -> `reveal:train:18143` | **func**: `ctrl_set_noise_sensitivity` | **project**: `chrome` | **sim**: 0.9756 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:16090
+++ reveal:train:18143
@@ -1,5 +1,5 @@
 static vpx_codec_err_t ctrl_set_noise_sensitivity ( vpx_codec_alg_priv_t * ctx , va_list args ) {
  struct vp9_extracfg extra_cfg = ctx -> extra_cfg ;
- extra_cfg . noise_sensitivity = CAST ( VP8E_SET_NOISE_SENSITIVITY , args ) ;
+ extra_cfg . noise_sensitivity = CAST ( VP9E_SET_NOISE_SENSITIVITY , args ) ;
  return update_extra_cfg ( ctx , & extra_cfg ) ;
  }
```

## reveal_clean_16099_11900
- **IDs**: `reveal:train:16099` -> `reveal:train:11900` | **func**: `data_create_arabic` | **project**: `chrome` | **sim**: 0.9959 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void * data_create_arabic ( const hb_ot_shape_plan_t * plan )`
- **after_sig**: `void * data_create_arabic ( const hb_ot_shape_plan_t * plan )`
```diff
--- reveal:train:16099
+++ reveal:train:11900
@@ -1,6 +1,6 @@
-static void * data_create_arabic ( const hb_ot_shape_plan_t * plan ) {
+void * data_create_arabic ( const hb_ot_shape_plan_t * plan ) {
  arabic_shape_plan_t * arabic_plan = ( arabic_shape_plan_t * ) calloc ( 1 , sizeof ( arabic_shape_plan_t ) ) ;
  if ( unlikely ( ! arabic_plan ) ) return NULL ;
  arabic_plan -> do_fallback = plan -> props . script == HB_SCRIPT_ARABIC ;
  for ( unsigned int i = 0 ;
  i < ARABIC_NUM_FEATURES ;
```

## reveal_clean_16110_11206
- **IDs**: `reveal:train:16110` -> `reveal:train:11206` | **func**: `eightsvx_decode_frame` | **project**: `debian` | **sim**: 0.9981 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:16110
+++ reveal:train:11206
@@ -39,11 +39,11 @@
  if ( buf_size <= 0 ) {
  * got_frame_ptr = 0 ;
  return avpkt -> size ;
  }
  frame -> nb_samples = buf_size * ( is_compr + 1 ) ;
- if ( ( ret = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  for ( ch = 0 ;
  ch < avctx -> channels ;
```
